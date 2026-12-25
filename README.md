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
minutes) and measured three things that are described below: how many acknowledged writes a partition costs (about 10 seconds of them after it has healed) and what `min-replicas-to-write` does about it, a
restart that takes all three servers back to an old snapshot, and a 3 second stall that turns a 4.3 second failover into
30.0 seconds of no service.

![A running cluster is cut and forked into universes, each given a different fault](docs/how-it-works.svg)

## Where to look

| The question | Where the answer is |
|---|---|
| What does it do with virtax? | The table under "What it does with virtax" below; [`group.py`](src/splitbrain/group.py) (cut, fork), [`overlay.py`](src/splitbrain/overlay.py), [`platform.py`](src/splitbrain/platform.py) (every SDK call it makes) |
| How hard was it? | "The parts that were hard" below; the integration tests in [`tests/test_real.py`](tests/test_real.py) that pin each one on real machines |
| How well is it built? | [`tests/`](tests) (126 unit tests, 7 on real microVMs), [the CI job](.github/workflows/ci.yml) and [a run of it](https://github.com/satanrayshe/splitbrain/actions/runs/51817303099), the raw results in [`results/`](results), and "Limits" at the end |
| Can I see it run? | "Run it" below: one command against any virtax cluster, or the `ci` workflow on a fork of this repository |

## Why fork a cluster

A failure test needs a cluster that is in the middle of real work: connections open, replication streaming, clients
writing, a history of writes already in place. The usual way to get there is to build a new cluster for every test and
warm it up, and then every test starts from a slightly different state.

With a group fork, every trial starts from a copy of the same running cluster, and a copy is ready in about
1.94 seconds where building and warming a new one took 12.3. Trials forked from the same
cut start from the same memory and disks. What differs between them is the fault, and the moment each machine is let
run again (up to 0.83 s apart within one universe). The suite takes a new cut for every batch of four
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
the median (0.07 to 1.35 s over 44 cuts), and that is how long the original cluster stands still.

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
  bench of [run 51813286163](results/run-51813286163/bench/bench.json), 0.51 s in this one. So one
  cut is taken and thrown away before the first batch.
- Each trial measures the step its fork saw (the guest's wall clock against its monotonic clock, fork against
  original) and does not begin while any sentinel reports TILT.

Over 170 forks, the largest step any machine of a universe saw was 0.71 s at the median and
1.32 s at most. 0 forks stepped a machine by more than 2 seconds, and 0 trials
found a sentinel in TILT and had to wait for it before they began. The machines of one universe do not come back at
quite the same moment: their steps differed by 0.21 s at the median and by up to 0.83 s.

Some cuts are slow: 5 of the 44 took 1.11 to 1.35 s and the rest 0.07 to 0.98 s. I
have not traced that into virtax. It matters because Sentinel forgives 2 seconds. In
[an earlier run](https://github.com/satanrayshe/splitbrain/actions/runs/51810138047) five forks made from two slow
cuts found their sentinels in TILT and waited about 30 s before their trials began (that run timed more than the
stillness and measured the step on the client only; its files are in
[`results/run-51810138047`](results/run-51810138047)). Two integration tests keep the finding itself: a fork of an old cut puts all three sentinels in
TILT, a fork of a fresh one does not.

### Counting what was lost

The client inside the cluster adds unique integers to a set through
Sentinel and logs every attempt with its outcome. A write that was acknowledged and is not in the final set is lost.
A universe inherits the history of the cluster it was forked from, so each trial reports what it lost of its own
writes apart from what it lost of the inherited ones.

## What it found

Every number below is from [one run of the experiment workflow](https://github.com/satanrayshe/splitbrain/actions/runs/51817330830)
on GitHub's hosted runners (4 vCPU, 15.6 GiB, kernel 7.0.0-1020-azure, virtax 0.1.21): 17
schedules, 5 runs of each, for each of two Redis configurations. 0 of the 170 trials
could not be run to their end. The Redis servers run with the image's defaults. Sentinel does not: it is set to
`down-after-milliseconds 3000` and `failover-timeout 10000` (its defaults are 30000 and 180000) so that a trial fits
in a minute. Every time below depends on those two values, and "stock settings" below means the Redis server's. The files are in [`results/run-51817330830`](results/run-51817330830).

![Acknowledged writes lost against the time the primary was cut off](docs/lost-writes.svg)

### A partition costs every write the old primary acknowledged

The stock settings put no bound on it. With the
primary cut off from its replicas but still reachable by clients, it goes on acknowledging writes, and all of them are
thrown away when it becomes a replica of the new primary. Cut off for 2 seconds, nothing was lost
(0 of 5 runs), because no failover started. Cut off for 15 seconds, the median loss was
4,896 of 6,533 acknowledged writes (4,791 to 4,970).

Part of that loss comes after the network is whole again. Of the 4,896, a median of 1,991
were written after the heal, and of the 2,819 lost to a 4 second cut, 2,041 were. Each write
records which server acknowledged it, and every lost one was acknowledged by the old primary
(r1 24,463 over the five 15 second runs). Its own sentinel logs `+switch-master` as soon as the cut heals, but
`+convert-to-slave` only 10 seconds later, and until then the old primary is still a primary and the writers that are
connected to it stay with it. So a cut that lasts just long enough for a failover costs about 10 seconds of writes
on top of the cut itself, which is why the line in the chart jumps between 2 and 4 seconds and then rises slowly.
During the cut the writers stayed with the old primary because the first sentinel they ask is the one on its own
machine, which was on the minority side and still named it.

With `min-replicas-to-write 1` and `min-replicas-max-lag 2` the primary stops accepting writes once it has heard
nothing from a replica for 2 seconds, and the same 15 second cut cost 518 (395 to 532), none
of them after the heal. The price is service: the clients went 23.7 s without an acknowledged write,
against 0.1 s under the stock settings. The
[Redis documentation on Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/)
describes the loss and the guard. The numbers here are for this write rate and for a `down-after` of 3 seconds.

### A primary that restarts within Sentinel's patience takes the cluster back in time

The servers run with the
stock image's settings, which write a snapshot to disk only now and then. When the primary is killed and comes back
1 second later, before any sentinel has called it down, it comes back with what its last snapshot held (nothing, if
there was none yet), is still the primary, and the replicas copy that. In 5 of 5 runs this lost writes:
a median of 605 of the 1,783 the trial itself had acknowledged, and a median of
2,290 that the cluster had acknowledged before the fork. `min-replicas-to-write` does not help
(5 of 5 runs lost writes with it). Restarting after 10 seconds lost nothing, because by then a replica
had been promoted. I did not keep the servers' own logs or the snapshot times, so the snapshot is my explanation
of the pattern (the lost writes are the newest ones, and no sentinel logged a failover) and not something the results
file proves. The Redis documentation warns about this in its
[notes on replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/).

### A 3 second stall makes a failover take half a minute

Two schedules crash the primary in the same way. In the
second, the replicas' machines are paused for 3 seconds and resumed one second before the crash. That stall is
synthetic: virtax's own capture stopped these machines for about 0.12 s. Their clocks step, their sentinels enter TILT, and nobody acts on the crash until it
ends. The longest time with no acknowledged write was 4.3 s (4.0 to 4.4) for the plain
crash and 30.0 s (29.8 to 30.4) with the stall before it. No write was lost in either. The
cost was the time without service.

### The same 10 seconds after a pause, an unplug or a hibernate

The two earlier runs each had a trial or two where pulling the primary's network card for 10 seconds (virtax
`unplug`, then `plug`) or hibernating it lost about 500 or 1,000 writes, in forked and in built clusters, and I could
not say why. With the acknowledging server recorded it is the same thing: in this run one hibernate trial on a built
cluster lost 498 writes, 497 of them after the wake, all acknowledged by the old primary, with `+convert-to-slave`
10 seconds after `+switch-master` in the sentinels' lines. It happens only when a writer goes back to the old primary
in the moment it returns, which is why it is occasional (0 of 5 unplug and 0 of 5
hibernate runs here in forked clusters). The guard closes it: no guarded run lost a write this way.

Redis server defaults, every schedule:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 447 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2925 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3356 | 11.2 (11.2 to 11.2) | r2 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3244 | 11.2 (11.2 to 11.2) | r2 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 605 (582 to 611) | 1783 | 1.1 (1.1 to 1.2) | r1 5 | 0 | r1 2992 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4865 | 4.3 (3.9 to 4.4) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1184 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1392 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2819 (2783 to 2890) | 4541 | 0.1 (0.0 to 0.1) | r2 2, r3 3 | 2041 | r1 14174 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3101 (3078 to 3169) | 4729 | 0.1 (0.0 to 0.1) | r2 2, r3 3 | 1937 | r1 15592 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3867 (3841 to 3876) | 5504 | 0.1 (0.0 to 0.1) | r2 4, r3 1 | 1931 | r1 19320 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4896 (4791 to 4970) | 6533 | 0.1 (0.0 to 0.1) | r2 1, r3 4 | 1991 | r1 24463 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 949 | 2.1 (2.0 to 2.2) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3404 | 6.2 (6.2 to 6.2) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3205 | 12.6 (12.1 to 12.7) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10999 | 4.3 (4.0 to 4.4) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5932 | 30.0 (29.8 to 30.4) | r2 5 |  |  |

With `min-replicas-to-write 1`, `min-replicas-max-lag 2`:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 426 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2931 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2596 | 11.1 (10.8 to 11.1) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3417 | 10.8 (10.8 to 11.1) | r3 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 605 (598 to 612) | 782 | 6.2 (6.1 to 6.3) | r1 5 | 0 | r1 3025 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4861 | 4.3 (3.9 to 4.3) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1188 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1384 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 567 (472 to 628) | 2211 | 11.9 (10.1 to 12.0) | r3 5 | 0 | r1 2743 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 528 (472 to 564) | 2136 | 13.5 (13.3 to 13.6) | r3 5 | 0 | r1 2616 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 548 (481 to 576) | 2244 | 17.6 (17.1 to 18.2) | r3 5 | 0 | r1 2709 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 518 (395 to 532) | 2182 | 23.7 (23.2 to 24.6) | r3 5 | 0 | r1 2441 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 809 | 2.5 (2.5 to 2.5) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3259 | 6.3 (6.3 to 6.3) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3402 | 12.8 (12.8 to 12.8) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11018 | 4.2 (4.1 to 4.3) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5752 | 29.9 (29.4 to 31.6) | r3 5 |  |  |

"Longest silence" is the longest time, from the start of the trial, in which the clients had no write acknowledged.
In the partition schedules it is near zero under stock settings because the cut-off primary keeps answering. Those
answers are the writes that are lost. It is measured at the client, which is `redis-py` as Alpine packages it, with a
1 second socket timeout. In the pause, unplug and hibernate rows it follows the length of the fault and not the
failover (the sentinels' lines in the results show a replica promoted about 5 seconds in), so the writers seem to
wait on the old primary until it answers again. Read those rows as what this client saw, not as how long Redis had no
primary.

## Fork against build

| | Seconds, median | Range | Runs | What is in it |
|---|---:|---|---:|---|
| Build a cluster for one trial | 12.3 | 12.0 to 12.7 | 10 | four disk copies, four boots, services started, 5 s of writes so there is a history |
| Fork one from a cut just taken | 1.94 | 0.63 to 3.44 | 170 | wait for the points' disks, four copies, four starts from points, re-pointing the overlay |
| Build, without the warm-up | 7.77 | 7.10 to 8.16 | 5 | `splitbrain bench` |
| Fork from a cut already in the pool | 0.78 | 0.51 to 1.17 | 8 | `splitbrain bench` |

Memory: with 8 forked universes alive (32 machines of 128 MiB), the host's available memory fell by
62 MiB for each universe of four machines, against 512 MiB of guest memory. This is one
measurement, of `MemAvailable` before and after, on an otherwise idle runner.

## Run it

You need a virtax cluster and its API address and key in `VIRTAX_API` and `VIRTAX_API_KEY`, the way `vx` reads
them. One node is enough.

```sh
pip install git+https://github.com/satanrayshe/splitbrain
splitbrain run                      # the default suite against a fork each, about 5 minutes
splitbrain run --variant guarded    # the same with min-replicas-to-write 1
splitbrain run --repeats 5 --cold 5 # what the numbers above came from
splitbrain bench                    # fork against build, and memory per universe
splitbrain clean                    # remove anything an interrupted run left behind
```

A schedule of your own is one line, times in seconds after the trial starts:

```sh
splitbrain run --schedule 'mine: 3 cut r1|r2,r3; 9 heal; 12 pause r2; 20 resume r2'
```

The faults are `cut A|B,C` and `heal` (partitions), `pause`/`resume`, `hibernate`/`wake` and `unplug`/`plug` (done by
virtax to the machine), and `crash`/`restart` (done to the server process). Results go to `results/latest/` as
`results.json` (every trial, with the sentinels' own log lines as evidence) and `RESULTS.md`.

With no virtax cluster at hand, fork this repository and run the `ci` workflow. [The job](.github/workflows/ci.yml)
installs virtax on a stock `ubuntu-24.04` runner with the [action in this repository](.github/actions/virtax/action.yml),
runs the integration tests and the default suite, and puts the table on the run's page. It took 8 minutes 3 seconds
from an empty runner in [this run](https://github.com/satanrayshe/splitbrain/actions/runs/51817303099). GitHub's
runners have `/dev/kvm` and a new enough kernel, so virtax's host module builds and loads there.

## Tests

- 126 unit tests of the parts that need no machine: the checker, the schedule language, the overlay's commands, the
  group logic against a fake platform, the reports. `pip install -e ".[dev]" && pytest`.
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
- CI installs the newest virtax release. The results record the SDK version (0.1.21) and not the server's, and
  the version of `redis-py` in the guests is whatever `redis:7-alpine` installs as `py3-redis`.
- The checker judges a set: it finds lost and phantom writes. It does not check linearizability.
- Everything here ran on single-node clusters. A cut can be made to outlive its worker (`keep` waits
  for the points to be whole in the pool), but forking on a different worker than the cut was taken on is not tested.
- A fork is visible to the guest: its clock steps by the age of the cut, 0.71 s at the median here. Software
  that watches its clock can notice, as Sentinel does above 2 seconds.
- Cuts use the pool. A 16 GiB pool ran out after about twelve cuts with four universes each, and writes waited
  for room. The runs above use 64 GiB. I have not measured how soon virtax gives back the room of a removed point.
- The timings are from 4 vCPU cloud machines running virtax under nested virtualisation, and
  the loss counts depend on the write rate (four writer threads, 20 ms between writes). Expect other numbers elsewhere; the
  shape of the results should hold.
- The seventeen schedules cover the faults I thought of. Choosing the next schedule from what earlier trials found
  is not built.

## Built for the Virtax Holiday Hackathon

Everything in this repository was written during the event (21 December 2026 to 2 January 2027). It builds on
virtax and its Python SDK, on the stock `redis:7-alpine` image, and on the `redis-py` client inside the guests.
The idea of judging a store by what it acknowledged against what it kept comes from
[Jepsen](https://jepsen.io/analyses), and running many failures from one saved state from deterministic-simulation
testing as [Antithesis](https://antithesis.com/) describes it. What is new
here is doing it with virtax points: a group cut, a fork that keeps a cluster's connections, and the handling of
what a fork does to a guest's clock.

MIT licence.
