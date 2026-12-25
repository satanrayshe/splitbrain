# splitbrain

Fork a whole running cluster on [virtax](https://github.com/boxd-sh/virtax) and give every copy a different failure.

![Part of the output of a real run: each line is one forked universe and what its cluster lost](docs/run.png)

virtax can capture one running machine as a point and start new machines from it. splitbrain does that for a group:
it captures every machine of a cluster at one instant, starts the whole group again on a network of its own with
the open TCP sessions between the machines still alive, and repeats that as often as there are failures to try. Each
copy gets one fault schedule (a partition, a pause, a crash, a pulled network card) and a checker then says what the
cluster lost.

The first target is Redis 7 with Sentinel. Against it, on a free GitHub Actions runner, splitbrain ran
170 trials in two jobs (the 85 forked trials of a job took about 16 and 17
minutes), a third job with Sentinel's own timeouts, and a search. What it found is described below:

- A cut that stops a machine for a third of a second can leave its sentinel refusing to act for 30 seconds, because
  the machine's clock is set backwards after it.
- How many acknowledged writes a partition costs (about 10 seconds of them after it has healed), what
  `min-replicas-to-write` does about it, and at what length of partition the loss begins.
- A restart that takes all three servers back to an old snapshot.
- A 3 second stall that turns a 4.3 second failover into 30.1 seconds of no service.

![A running cluster is cut and forked into universes, each given a different fault](docs/how-it-works.svg)

## Where to look

| The question | Where the answer is |
|---|---|
| What does it do with virtax? | The table under "What it does with virtax" below; [`group.py`](src/splitbrain/group.py) (cut, fork), [`overlay.py`](src/splitbrain/overlay.py), [`platform.py`](src/splitbrain/platform.py) (every SDK call it makes) |
| How hard was it? | "The parts that were hard" below; [`search.py`](src/splitbrain/search.py) (bisect, profile, generate, shrink); the clock finding at the top of "What it found"; the integration tests in [`tests/test_real.py`](tests/test_real.py) that pin each one on real machines |
| How well is it built? | [`tests/`](tests) (157 unit tests, 7 on real microVMs), [the CI job](.github/workflows/ci.yml) and [a run of it](https://github.com/satanrayshe/splitbrain/actions/runs/51831778481), the raw results in [`results/`](results), and "Limits" at the end |
| Can I see it run? | "Run it" below: one command against any virtax cluster, or the `ci` workflow on a fork of this repository |

## Why fork a cluster

A failure test needs a cluster that is in the middle of real work: connections open, replication streaming, clients
writing, a history of writes already in place. The usual way to get there is to build a new cluster for every test and
warm it up, and then every test starts from a slightly different state.

With a group fork, every trial starts from a copy of the same running cluster, and a copy is ready in about
2.58 seconds (1.71 in the guarded runs) where building and warming a new one took
12.1. Trials forked from the same
cut start from the same memory and disks. What differs between them is the fault, and the moment each machine is let
run again (up to 0.63 s apart within one universe). The suite takes a new cut for every batch of four
universes, for the reason given under "The clock", and puts four different schedules in a batch.

## What it does with virtax

| Step | What happens | virtax features used | Code |
|---|---|---|---|
| Bake | Boots the stock `redis:7-alpine` image, installs what the guests need, stops it and keeps its disk | `disk.from_image`, `machine.create(FromOci)`, `inside.exec`, `machine.stop` | [`lab.py`](src/splitbrain/lab.py) `bake` |
| Build | Copies that disk four times, boots r1, r2, r3 and c1 on one network, starts Redis, Sentinel and a writing client | `disk.copy`, `network.create`, `fs.write`, `inside.exec` | [`lab.py`](src/splitbrain/lab.py) `build` |
| Cut | Pauses all four, captures all four, resumes all four | `machine.pause`, `machine.capture`, `machine.resume` | [`group.py`](src/splitbrain/group.py) `cut` |
| Fork | Starts each machine from its point on a new network with a copy of the point's disk, then points each guest at its peers' new addresses | `machine.create(FromPoint)`, `disk.copy` of a point's disk, `network.create` | [`group.py`](src/splitbrain/group.py) `fork`, [`overlay.py`](src/splitbrain/overlay.py) |
| Fault | Applies the schedule | `machine.pause`/`resume`, `hibernate`/`wake`, `unplug`/`plug` for platform faults; `inside.exec` for partitions and crashes | [`lab.py`](src/splitbrain/lab.py) `apply` |
| Judge | Stops the writers, reads their log and the final set, compares | `inside.exec` | [`check.py`](src/splitbrain/check.py) |
| Clean | Removes every machine, point, disk and network it made, found by label | labels on everything, `list(labels=)` | [`platform.py`](src/splitbrain/platform.py) `sweep` |

All of it goes through the official Python SDK (`virtax` 0.1.21 on PyPI). There is no patch to virtax and nothing
runs on the host outside its API.

## The parts that were hard

### One instant for the whole group

`cut` pauses every machine before it captures any, and resumes none until all are
captured. The pauses are asked for together and the captures are taken one after another. A machine paused a moment later than another may have sent packets the other never received, but no
machine has received something another has not yet sent, so the four points together are a state the cluster could
really have been in. TCP retransmits what was in flight. A cut of four machines took 0.13 s at
the median by the API's clock (pause sent to resume answered; 0.08 to 1.58 s over 44 cuts). The guests' own
clocks say they stand still for about 0.3 s; both numbers are taken apart under "The clock".

### A copy that keeps its connections

Two virtax networks cannot share an address range, so a forked machine gets
a new address, and a TCP session bound to the old one would die. The guests therefore talk over a VXLAN device set up
inside each of them (the virtax guest kernel has it built in), with fixed inner addresses and static forwarding
entries. The device and the sessions on it are part of the captured memory. After a fork, one `bridge fdb replace`
per peer tells each guest where its peers are now, and the sessions carry on. An integration test checks this on
real machines: the replicas' links to their primary have the same addresses and ports inside the fork as before the
cut, and their age has kept counting, so they were not reconnected ([`tests/test_real.py`](tests/test_real.py)). Partitions are made the same way, by deleting
forwarding entries.

### The clock

virtax sets a guest's wall clock right whenever it lets the guest run again, so a machine started from
a point sees time jump forward by the age of the point. Sentinel treats a jump of more than 2 seconds as a sign that
its host cannot be trusted and does nothing for 30 seconds, failovers included. The first version of splitbrain
forked from a cut that was a minute old, and every fault test failed because no sentinel would act. What it does
now:

- Each batch of universes gets a cut of its own, taken just before it is forked.
- A fork does not wait for the point to be whole in the pool. It retries while virtax answers `NotReady`.
- The first fork from a machine's first point can wait seconds for the point's disk to be copyable: 8.05 s in the
  bench of [run 51813286163](results/run-51813286163/bench/bench.json), 1.04 s in this one. So one
  cut is taken and thrown away before the first batch.
- Every server runs a watcher of eight lines that looks at its wall clock and its monotonic clock every 50 ms and
  notes when the wall clock was set (the two moved by different amounts) and when the machine stood still (both
  moved a quarter of a second or more). No trial begins while any sentinel reports TILT.

What a forked server sees, over the 200 forks of this run: its wall clock jumps 0.95 s at the
median (0.38 to 1.80), which is the age of the cut plus the time the restore took.
411 of 595 servers then stood still once more within a second and a half, for 0.44 s
at the median and up to 1.16 s. Both clocks moved in those, so the virtual CPU was not running: 16
machines were being restored on 4 cores. 4 forks found a sentinel in TILT and waited about 30 s
before their trials began. The cruder measure each trial also reports (wall clock against monotonic, fork against
original: 0.88 s at the median and 1.34 at most in the two main jobs) under-reads what a sentinel sees, because a restored
guest's monotonic clock moves too.

Two more things the watcher settled:

- The time a cut takes as the API sees it (pause sent to resume answered) is not the time the guests stand still.
  7 of the 52 cuts took 0.76 to 1.58 s by the API and the rest 0.08 to 0.19 s. The
  slow ones are the 8th, 15th and 22nd cut of every job in the last three runs, and I have not found why in virtax's
  source. The guests did not stand still for longer in the slow ones than in the others (up to 0.40 s
  in any cut; the watcher notes nothing under 0.25 s).
- A fork's machines run for a moment before the overlay is re-pointed at their new addresses: 1.35 s
  at the median and 2.33 s at most over the 170 forks of the two main jobs, measured from the first machine
  confirmed started. Sentinel's down-after was 3 s. A universe that runs unstitched for down-after or longer is
  reported as broken and not judged; none did.

Two integration tests keep the first finding itself: a fork of an old cut puts all three sentinels in TILT, a fork
of a fresh one does not.

### Counting what was lost

The client inside the cluster adds unique integers to a set through
Sentinel and logs every attempt with its outcome. A write that was acknowledged and is not in the final set is lost.
A universe inherits the history of the cluster it was forked from, so each trial reports what it lost of its own
writes apart from what it lost of the inherited ones.

## What it found

Every number below is from [one run of the experiment workflow](https://github.com/satanrayshe/splitbrain/actions/runs/51830452171)
on GitHub's hosted runners (4 vCPU, 15.6 GiB, kernel 7.0.0-1020-azure, virtax 0.1.21): 17
schedules, 5 runs of each, for each of two Redis configurations. 0 of the 170 trials
could not be run to their end. The Redis servers run with the image's defaults. Sentinel does not: it is set to
`down-after-milliseconds 3000` and `failover-timeout 10000` (its defaults are 30000 and 180000) so that a trial fits
in a minute. How soon a failover starts depends on the first of them. Two other times below do not depend on either: Sentinel
waits 10 seconds (four of its 2 second publish periods) before it makes a returning primary a replica, and TILT
always lasts 30 seconds. The two configurations are called "Redis defaults" and "guarded" below; both have Sentinel's
down-after at 3 s. A third run with Sentinel's own timeouts is under "With Sentinel as it ships". The files are in [`results/run-51830452171`](results/run-51830452171).

![Acknowledged writes lost against the time the primary was cut off](docs/lost-writes.svg)

### A cut that stops a machine for a third of a second can put its sentinel in TILT for thirty seconds

This one is about the cluster being cut, not about its forks, and I missed it for two runs. In
[run 51817330830](results/run-51817330830) the base cluster's own r1 logged `+tilt` and `-tilt` 30 s later, and 61
later trials carry those two lines in their inherited logs; [run 51810138047](results/run-51810138047) has the same
from r3. Nothing in those runs said why. With the watcher in every guest, this run caught it 3 times in
52 cuts:

| job | server | pause to resume, as the API timed it | the machine stood still | then its wall clock was set | `+tilt` logged |
|---|---|---:|---:|---:|---|
| Redis defaults | r1 | 0.172 s | 0.300 s | -0.239 s | 1 ms from the return of the cut call |
| Redis defaults | r2 | 0.112 s | 0.268 s | -0.286 s | 4 ms from the return of the cut call |
| Sentinel as it ships | r1 | 0.757 s | 0.262 s | -0.137 s | 2 ms from the return of the cut call |

Each time the machine stood still for about 0.3 s and then its wall clock went backwards, and its sentinel logged
`+tilt` within milliseconds of the cut. Sentinel enters TILT when the time between two ticks of its timer is over
2 s or negative, and it ticks ten or more times a second, so a clock set back by more than a tick is enough.

Why the clock goes back, as far as virtax's source and the watcher show. A paused machine's kvmclock keeps running,
so when the machine runs again it already has the right time: the watcher sees both clocks jump by the length of
the pause. virtax then writes the host's time into a page the guest can read (`resumed: now()` in
`worker/vmm/src/vm/comeback.rs`) and its guest module sets the wall clock to it (`do_settimeofday64` in
`guest/kernel/c/main.c`). That stamp is as old as the guest took to act on it. So after every resume the wall
clock sits behind the host by that delay, and it moves backwards whenever this delay is longer than the last one.
Over the 52 cuts the three servers' wall clocks were set by more than 30 ms 80 times,
43 of them backwards, by up to 0.286 s. 11 were backwards by
more than 0.1 s, and 3 of those ended in TILT, the two largest among them.

What I can and cannot say about the cost. One sentinel of three in TILT leaves two that can still agree, and no cut
put two in TILT at once, so I did not see a failover delayed by a cut. What two in TILT cost is the stall schedule
below: 30.1 s without a primary where 4.3 s is usual. The runner was busy each time
(a cut is followed at once by 16 machines being restored on 4 cores); I have not measured an idle host, where the
delay and so the step should be smaller.

The forked trials were not affected. A cut captures its machines before it resumes them, so a fork cannot inherit a
TILT that its own cut causes, and the suite now waits for the base to be out of TILT before each cut. It never had
to wait in this run: the next cut always came more than 30 s later. In the two earlier runs the trials forked
after the base's TILT began with their own sentinels out of TILT (their waits were about 0.2 s).

### A partition costs every write the old primary acknowledged

Redis's defaults put no bound on it. With the
primary cut off from its replicas but still reachable by clients, it goes on acknowledging writes, and all of them are
thrown away when it becomes a replica of the new primary. Cut off for 2 seconds, nothing was lost
(2 of 5 runs), because no failover started. Cut off for 15 seconds, the median loss was
4,496 of 5,920 acknowledged writes (4,326 to 4,620).

Part of that loss comes after the network is whole again. Of the 4,496, a median of 1,808
were written after the heal, and of the 2,622 lost to a 4 second cut, 1,918 were. Each write
records which server acknowledged it, and every lost one was acknowledged by the old primary
(r1 22,455 over the five 15 second runs). Its own sentinel logs `+switch-master` as soon as the cut heals, but
`+convert-to-slave` only 10 seconds later, and until then the old primary is still a primary and the writers that are
connected to it stay with it. So a cut that lasts just long enough for a failover costs about 10 seconds of writes
on top of the cut itself, which is why the line in the chart jumps between 2 and 4 seconds and then rises slowly.
During the cut the writers stayed with the old primary because their connections to it kept working: `redis-py`
asks Sentinel who the primary is only when it has to open a connection.

With `min-replicas-to-write 1` and `min-replicas-max-lag 2` the primary stops accepting writes once it has heard
nothing from a replica for 2 seconds, and the same 15 second cut cost 580 (520 to 664), none
of them after the heal. The price is service: the clients went 23.2 s without an acknowledged write,
against 0.1 s with Redis defaults. The
[Redis documentation on Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/)
describes the loss and the guard. The numbers here are for this write rate and for a `down-after` of 3 seconds.

### A primary that restarts within Sentinel's patience takes the cluster back in time

The servers run with the
image's default settings, which write a snapshot to disk only now and then. When the primary is killed and comes back
1 second later, before any sentinel has called it down, it comes back with what its last snapshot held (nothing, if
there was none yet), is still the primary, and the replicas copy that. In 5 of 5 runs this lost writes:
a median of 496 of the 1,587 the trial itself had acknowledged, and a median of
1,450 that the cluster had acknowledged before the fork. `min-replicas-to-write` does not help
(5 of 5 runs lost writes with it). Restarting after 10 seconds lost nothing, because by then a replica
had been promoted. I did not keep the servers' own logs or the snapshot times, so the snapshot is my explanation
of the pattern (the lost writes are the newest ones, and no sentinel logged a failover) and not something the results
file proves. The Redis documentation warns about this in its
[notes on replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/).

### A 3 second stall makes a failover take half a minute

Two schedules crash the primary in the same way. In the
second, the replicas' machines are paused for 3 seconds and resumed one second before the crash. That stall is
synthetic, and longer than what a cut does to a machine (about 0.3 s, see above). Their clocks step, their sentinels enter TILT, and nobody acts on the crash until it
ends. The longest time with no acknowledged write was 4.3 s (3.5 to 4.4) for the plain
crash and 30.1 s (29.4 to 30.3) with the stall before it. No write was lost in either. The
cost was the time without service.

### The same 10 seconds after a pause, an unplug or a hibernate

The two earlier runs each had a trial or two where pulling the primary's network card for 10 seconds (virtax
`unplug`, then `plug`) or hibernating it lost about 500 or 1,000 writes, in forked and in built clusters, and I could
not say why. With the acknowledging server recorded it is the same thing: in this run one hibernate trial on a built
cluster lost 498 writes, 497 of them after the wake, all acknowledged by the old primary, with `+convert-to-slave`
10 seconds after `+switch-master` in the sentinels' lines. It happens only when a writer goes back to the old primary
in the moment it returns, which is why it is occasional (0 of 5 unplug and 1 of 5
hibernate runs here in forked clusters). The guard closes it: no guarded run lost a write this way.

Redis server defaults, every schedule:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 377 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2669 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2688 | 12.1 (12.1 to 12.1) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 1 of 5 | 0 (0 to 929) | 2940 | 12.1 (10.4 to 12.1) | r3 5 | 922 | r1 929 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 496 (445 to 543) | 1587 | 1.1 (1.1 to 1.2) | r1 5 | 0 | r1 2478 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4440 | 4.3 (3.9 to 4.4) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1039 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 2 of 5 | 0 (0 to 1935) | 1245 | 0.0 (0.0 to 0.1) | r1 3, r3 2 | 1886 | r1 3772 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2622 (2612 to 2643) | 4118 | 0.1 (0.0 to 0.1) | r3 5 | 1918 | r1 13124 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 2928 (2859 to 2974) | 4486 | 0.1 (0.0 to 0.1) | r3 5 | 1839 | r1 14622 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3618 (3582 to 3651) | 5069 | 0.1 (0.0 to 0.1) | r3 5 | 1861 | r1 18068 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4496 (4326 to 4620) | 5920 | 0.1 (0.0 to 0.1) | r3 5 | 1808 | r1 22455 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 764 | 2.3 (2.3 to 2.4) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 2952 | 6.1 (6.1 to 6.2) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3021 | 12.1 (12.1 to 12.2) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10118 | 4.3 (3.5 to 4.4) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5591 | 30.1 (29.4 to 30.3) | r3 5 |  |  |

With `min-replicas-to-write 1`, `min-replicas-max-lag 2`:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 406 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2925 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2386 | 14.9 (10.3 to 14.9) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 2666 | 10.5 (10.3 to 14.9) | r3 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 593 (588 to 608) | 768 | 6.2 (6.1 to 7.2) | r1 5 | 0 | r1 2983 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4862 | 4.3 (4.3 to 4.4) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1184 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1373 | 0.0 (0.0 to 2.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 519 (412 to 812) | 2188 | 12.0 (10.1 to 13.1) | r3 5 | 0 | r1 2806 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 547 (472 to 580) | 2248 | 13.3 (13.2 to 13.8) | r3 5 | 0 | r1 2653 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 524 (428 to 608) | 2161 | 17.5 (17.0 to 18.4) | r3 5 | 0 | r1 2645 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 580 (520 to 664) | 2233 | 23.2 (22.9 to 23.7) | r3 5 | 0 | r1 2914 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 829 | 2.6 (2.6 to 2.6) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3255 | 7.0 (7.0 to 7.0) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3185 | 12.1 (12.0 to 12.1) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11070 | 4.3 (3.8 to 4.4) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5701 | 30.1 (29.9 to 31.7) | r3 5 |  |  |

"Longest silence" is the longest time, from the start of the trial, in which the clients had no write acknowledged.
In the partition schedules it is near zero with Redis defaults because the cut-off primary keeps answering. Those
answers are the writes that are lost. It is measured at the client, which is `redis-py` as Alpine packages it, with a
1 second socket timeout. In the pause, unplug and hibernate rows it follows the length of the fault and not the
failover (the sentinels' lines in the results show a replica promoted about 5 seconds in), so the writers seem to
wait on the old primary until it answers again. Read those rows as what this client saw, not as how long Redis had no
primary.

### Searching for the edge instead of listing schedules

The fixed schedules say what a partition of 2 s does and what one of 4 s does. Because a copy costs about two
seconds, the question in between can be asked directly. `splitbrain search` cuts the base, forks four copies, gives
each a partition of a different length between one that loses nothing and one that loses writes, keeps the interval
where the answer changes, and cuts again. Each bisection below is three rounds of four forks.

| configuration | bisection | narrowed to | rounds | forks | shortest that lost writes | longest that lost none |
|---|---:|---|---:|---:|---:|---:|
| Redis defaults | 1 | 3.272 to 3.304 s | 3 | 12 | 3.304 s | 3.368 s |
| Redis defaults | 2 | 3.272 to 3.304 s | 3 | 12 | 3.304 s | 3.368 s |
| Redis defaults | 3 | 3.4 to 3.432 s | 3 | 12 | 3.432 s | 3.528 s |
| guarded | 1 | 3.4 to 3.432 s | 3 | 12 | 3.432 s | 3.496 s |
| guarded | 2 | 3.4 to 3.432 s | 3 | 12 | 3.432 s | 3.464 s |
| guarded | 3 | 3.4 to 3.432 s | 3 | 12 | 3.432 s | 3.4 s |

Loss does not grow from nothing. A partition either ends before a failover has begun and loses no write, or it
does not, and then about 2,836 writes are gone with Redis defaults (about 566 guarded),
most of them from the 10 seconds after the heal.

And the edge is not a point: in the table a longer partition sometimes lost nothing where a shorter one lost
writes. A bisection assumes one edge, so the interval it ends on is a single sample. The command therefore takes
seven lengths from below the shortest partition that lost writes to above the longest that lost none, and forks each
eight times, the lengths taking turns so that every cut serves several of them:

| configuration | partition | forks | lost writes in | lost when it lost (median) |
|---|---:|---:|---:|---:|
| Redis defaults | 3.004 s | 8 | 1 | 2,089 |
| Redis defaults | 3.141 s | 8 | 2 | 2,094 |
| Redis defaults | 3.279 s | 8 | 5 | 2,766 |
| Redis defaults | 3.416 s | 8 | 2 | 2,828 |
| Redis defaults | 3.553 s | 8 | 3 | 2,884 |
| Redis defaults | 3.691 s | 8 | 5 | 2,796 |
| Redis defaults | 3.828 s | 8 | 7 | 2,890 |
| guarded | 3.132 s | 8 | 1 | 168 |
| guarded | 3.243 s | 8 | 2 | 404 |
| guarded | 3.353 s | 8 | 4 | 690 |
| guarded | 3.464 s | 8 | 5 | 679 |
| guarded | 3.575 s | 8 | 7 | 704 |
| guarded | 3.685 s | 8 | 7 | 612 |
| guarded | 3.796 s | 8 | 8 | 586 |

With the guard the share of forks that lost writes climbs from 1 of 8 at 3.13 s to 8 of 8 at 3.80 s. With Redis
defaults it is rougher, from 1 of 8 at 3.00 s to 7 of 8 at 3.83 s, and not in step in between. So with Sentinel's
down-after at 3 s, a partition of 3.0 s can already cost every write the old primary took, and one of 3.8 s nearly
always does. I did not measure what decides a run inside that band. These are 56 forks to a configuration.

The same command then makes schedules from seeds: one to three faults, each on a different server, at most one of
them a partition, with random starts and lengths. Every seed is run as a fork, and a schedule that lost writes is
shrunk: each round forks every schedule that is one step simpler (one fault removed, or one fault half as long) and
keeps the first that still loses writes, until none does.

| configuration | seed | lost | as generated | smallest that still lost writes | steps taken |
|---|---:|---:|---|---|---:|
| Redis defaults | 10 | 358 | 2 crash r1; 4 restart r1; 7 hibernate r3; 8 unplug r2; 9 wake r3; 16 plug r2 | 2 crash r1; 3 restart r1 | 3 |
| Redis defaults | 15 | 1,336 | 7 crash r1; 8 restart r1 | 7 crash r1; 8 restart r1 | 0 |
| guarded | 10 | 398 | 2 crash r1; 4 restart r1; 7 hibernate r3; 8 unplug r2; 9 wake r3; 16 plug r2 | 2 crash r1; 3 restart r1 | 3 |
| guarded | 15 | 1,308 | 7 crash r1; 8 restart r1 | 7 crash r1; 8 restart r1 | 0 |

2 of 16 seeds lost writes with Redis defaults and 2 of 16 guarded.
All of them contain a crash of the primary that is restarted within Sentinel's patience, which is the finding above,
reached here without being told where to look. The seeds found nothing the fixed schedules had not. The full list:

<details><summary>Every seed and what it lost</summary>

| seed | schedule | lost, Redis defaults | lost, guarded |
|---:|---|---:|---:|
| 1 | 4 cut r3\|r1,r2; 5 heal | 0 | 0 |
| 2 | 4 cut r1\|r2,r3; 6 heal | 0 | 0 |
| 3 | 3 crash r3; 7 restart r3 | 0 | 0 |
| 4 | 7 cut r2\|r1,r3; 15 heal | 0 | 0 |
| 5 | 3 cut r3\|r1,r2; 4 heal; 5 unplug r1; 7 plug r1; 8 unplug r2; 10 plug r2 | 0 | 0 |
| 6 | 2 cut r1\|r2,r3; 4 heal; 8 crash r2; 8 unplug r3; 9 plug r3; 12 restart r2 | 0 | 0 |
| 7 | 2 cut r1\|r2,r3; 4 pause r2; 14 heal; 16 resume r2 | 0 | 0 |
| 8 | 3 unplug r2; 5 plug r2 | 0 | 0 |
| 9 | 3 hibernate r3; 4 cut r2\|r1,r3; 5 wake r3; 16 heal | 0 | 0 |
| 10 | 2 crash r1; 4 restart r1; 7 hibernate r3; 8 unplug r2; 9 wake r3; 16 plug r2 | 358 | 398 |
| 11 | 3 pause r2; 6 unplug r3; 15 resume r2; 18 plug r3 | 0 | 0 |
| 12 | 5 pause r2; 5 hibernate r3; 6 resume r2; 9 wake r3 | 0 | 0 |
| 13 | 7 pause r2; 7 pause r1; 9 resume r2; 9 resume r1 | 0 | 0 |
| 14 | 3 crash r3; 7 restart r3 | 0 | 0 |
| 15 | 7 crash r1; 8 restart r1 | 1,336 | 1,308 |
| 16 | 2 unplug r3; 5 hibernate r2; 7 wake r2; 10 plug r3 | 0 | 0 |

</details>

### With Sentinel as it ships

Everything above has Sentinel's down-after at 3 s and its failover-timeout at 10 s. Sentinel ships with 30 s and
180 s. A third job runs 30 forked trials with those (`--variant sentinel-defaults`), with longer faults,
because a failover that waits 30 s cannot show in a 15 s partition.

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 420 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 4854 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10765 (10730 to 10805) | 12488 | 0.1 (0.0 to 0.1) | r3 5 | 2034 | r1 53831 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 5095 | 32.8 (31.9 to 32.8) | r3 5 |  |  |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16640 | 30.9 (30.6 to 31.3) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16449 | 30.7 (30.6 to 31.0) | r3 5 |  |  |

- A 20 s partition loses nothing: it ends before Sentinel calls the primary down.
- A 45 s partition loses 10,765 acknowledged writes (10,730 to 10,805), everything the cut-off primary
  took for 45 s and then for about 10 s more after the heal. The longer patience makes this loss larger.
- A crashed primary is replaced after 30.9 s (30.6 to 31.3).
- The 3 s stall of the replicas makes no difference here: 30.7 s (30.6 to 31.0). TILT
  lasts 30 s and so does the wait before the primary is called down, so the sentinels are out of TILT just as they
  would have acted anyway. The half-minute stall finding belongs to clusters tuned to fail over in a few seconds.

## Fork against build

| | Seconds, median | Range | Runs | What is in it |
|---|---:|---|---:|---|
| Build a cluster for one trial | 12.1 | 11.9 to 12.3 | 10 | four disk copies, four boots, services started, 5 s of writes so there is a history |
| Fork one from a cut just taken, Redis defaults | 2.58 | 0.89 to 3.38 | 85 | as the row below |
| Fork one from a cut just taken, guarded | 1.71 | 0.58 to 2.02 | 85 | wait for the points' disks, four copies, four starts from points, re-pointing the overlay |
| Build, without the warm-up | 7.48 | 7.12 to 7.96 | 5 | `splitbrain bench` |
| Fork from a cut already in the pool | 0.73 | 0.53 to 1.06 | 8 | `splitbrain bench` |

Memory: with 8 forked universes alive (32 machines of 128 MiB), the host's available memory fell by
61 MiB for each universe of four machines, against 512 MiB of guest memory. This is one
measurement, of `MemAvailable` before and after, on an otherwise idle runner.

## Run it

You need a virtax cluster and its API address and key in `VIRTAX_API` and `VIRTAX_API_KEY`, the way `vx` reads
them. One node is enough.

```sh
pip install git+https://github.com/satanrayshe/splitbrain
splitbrain run                      # the default suite against a fork each, about 5 minutes
splitbrain run --variant guarded    # the same with min-replicas-to-write 1
splitbrain run --variant sentinel-defaults   # Sentinel's own 30 s and 180 s, longer faults
splitbrain search                   # bisect where loss begins, profile the edge, seeds, shrinking
splitbrain run --repeats 5 --cold 5 # what the numbers above came from
splitbrain bench                    # fork against build, and memory per universe
splitbrain clean                    # remove anything an interrupted run left behind
```

A schedule of your own is one line, times in seconds after the trial starts:

```sh
splitbrain run --schedule 'mine: 3 cut r1|r2,r3; 9 heal; 12 pause r2; 20 resume r2'
```

The faults are `cut A|B,C` and `heal` (partitions), `pause`/`resume`, `hibernate`/`wake` and `unplug`/`plug` (done by
virtax to the machine), and `crash`/`restart` (done to the server process). A crash or restart inside a machine
that is paused, hibernated or unplugged at that moment is refused when the line is read. Results go to
`results/latest/` as `results.json` (every trial, with the sentinels' own log lines and each server's clock events
as evidence) and `RESULTS.md`, and they are written before the cleanup, and again if a run dies part of the way.

With no virtax cluster at hand, fork this repository and run the `ci` workflow. [The job](.github/workflows/ci.yml)
installs virtax on a stock `ubuntu-24.04` runner with the [action in this repository](.github/actions/virtax/action.yml),
runs the integration tests and the default suite, and puts the table on the run's page. It took 7 minutes 50 seconds
from an empty runner in [this run](https://github.com/satanrayshe/splitbrain/actions/runs/51831778481). GitHub's
runners have `/dev/kvm` and a new enough kernel, so virtax's host module builds and loads there.

## Tests

- 157 unit tests of the parts that need no machine: the checker, the schedule language, the overlay's commands, the
  group logic against a fake platform, the search (bisection, generation, shrinking), the reports.
  `pip install -e ".[dev]" && pytest`.
- 7 integration tests that run on real microVMs in CI (`pytest -m virtax`): a forked cluster keeps its TCP sessions;
  what is written in one universe is in no other; an old cut puts Sentinel in TILT and a fresh one does not; with no
  fault nothing is lost; a cut-off primary loses what it acknowledged alone; a paused primary is replaced.
- CI then runs the whole default suite and fails if a trial breaks or anything is left on the cluster.

## Limits

- Redis with Sentinel is the only system wired in. The group cut, fork, overlay and schedules know
  nothing about Redis, and its commands are in one file ([`targets/redis_sentinel.py`](src/splitbrain/targets/redis_sentinel.py)),
  but `lab.py` still imports that file by name. A second target needs that seam cut first.
- The control trial is short (a few seconds of writes). It shows that a fork alone loses nothing in that time, not
  over the 15 to 60 seconds the fault trials run.
- CI installs the newest virtax release. The results record the SDK version (0.1.21) and not the server's. The
  Redis image is named by its digest, and every results file records what was in the guests
  (redis-py 6.1.0; Redis server v=7.4.12 sha=00000000:0 malloc=jemalloc-5.3.0 bits=64 build=97c9b7ac751c8f00). `redis-py` is Alpine's `py3-redis` package of that image, not a version asked for by number.
- The cause given for the sentinel's TILT after a cut is read from virtax's source and matched to three events. I
  have not changed virtax to confirm it, and nothing was measured on an idle host.
- The checker judges a set: it finds lost and phantom writes. It does not check linearizability.
- Everything here ran on single-node clusters. A cut can be made to outlive its worker (`keep` waits
  for the points to be whole in the pool), but forking on a different worker than the cut was taken on is not tested.
- A fork is visible to the guest: its wall clock jumps by the age of the cut and the time of the restore,
  0.95 s at the median here. Software that watches its clock can notice, as Sentinel does above 2 seconds.
- Cuts use the pool. A 16 GiB pool ran out after about twelve cuts with four universes each, and writes waited
  for room. The runs above use 64 GiB. I have not measured how soon virtax gives back the room of a removed point.
- The timings are from 4 vCPU cloud machines running virtax under nested virtualisation, and
  the loss counts depend on the write rate (four writer threads, 20 ms between writes). Expect other numbers elsewhere; the
  shape of the results should hold.
- The search is small: one bisected quantity (the length of a partition of the primary), 16 seeds to a
  configuration, and a shrinker that tries one fault less or one fault half as long. The seeds found nothing the
  fixed schedules had not. Each fork is one sample, so a schedule that loses writes one time in ten can be shrunk
  wrongly or missed.

## Built for the Virtax Holiday Hackathon

Everything in this repository was written during the event (21 December 2026 to 2 January 2027). It builds on
virtax and its Python SDK, on the stock `redis:7-alpine` image, and on the `redis-py` client inside the guests.
The idea of judging a store by what it acknowledged against what it kept comes from
[Jepsen](https://jepsen.io/analyses), and running many failures from one saved state from deterministic-simulation
testing as [Antithesis](https://antithesis.com/) describes it. What is new
here is doing it with virtax points: a group cut, a fork that keeps a cluster's connections, a search that spends
forks to find where a failure begins, and the measuring of what a cut and a fork do to a guest's clocks.

MIT licence.
