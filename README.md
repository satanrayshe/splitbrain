# splitbrain

Fork a whole running cluster on [virtax](https://github.com/boxd-sh/virtax) and give every copy a different failure.

![Part of the output of a real run: each line is one forked universe and what its cluster lost](docs/run.png)

virtax can capture one running machine as a point and start new machines from it. splitbrain does that for a group:
it captures every machine of a cluster at the same instant, starts the whole group again on a network of its own with
the open TCP sessions between the machines still alive, and repeats that as often as there are failures to try. Each
copy gets one fault schedule (a partition, a pause, a crash, a pulled network card) and a checker then says what the
cluster lost.

The first target is Redis 7 with Sentinel. Against it, on a free GitHub Actions runner, splitbrain ran
170 trials in two jobs (the 85 forked trials of a job took about 14
minutes) and measured three things that are described below: how many acknowledged writes a partition costs and what `min-replicas-to-write` does about it, a
restart that takes all three servers back to an old snapshot, and a 3 second stall that turns a 4.3 second failover into
30.1 seconds of no service.

![One cluster is cut once and forked into many universes](docs/how-it-works.svg)

## Why fork a cluster

A failure test needs a cluster that is in the middle of real work: connections open, replication streaming, clients
writing, a history of writes already in place. The usual way to get there is to build a new cluster for every test and
warm it up, and then every test starts from a slightly different state.

With a group fork, every trial starts from a copy of the same running cluster, and a copy is ready in about
2.56 seconds where building and warming a new one took 12.7. Two trials forked from the same
cut differ only in the fault they are given.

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
captured. A machine paused a moment later than another may have sent packets the other never received, but no
machine has received something another has not yet sent, so the four points together are a state the cluster could
really have been in. TCP retransmits what was in flight. A cut of four machines took 0.34 s at
the median (0.28 to 1.52 s over 44 cuts), and that is how long the original cluster stands still.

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
- A machine's first capture writes all of its memory and takes seconds; later ones write what changed. So one cut
  is taken and thrown away before the first batch.
- Each trial measures the step its fork saw (the guest's wall clock against its monotonic clock, fork against
  original) and does not begin while any sentinel reports TILT.

Over 170 forks, the largest step any machine of a universe saw was 0.90 s at the median and
1.50 s at most. 0 forks stepped a machine by more than 2 seconds, and 0 trials
found a sentinel in TILT and had to wait for it before they began. The machines of one universe do not come back at
quite the same moment: their steps differed by 0.40 s at the median and by up to 1.35 s.

Every seventh cut was slow. 6 of the 44 cuts took 1.34 to 1.52 s and the rest
0.28 to 0.44 s. I have not traced that into virtax; a periodic merge of memory layers would fit. It matters
because Sentinel forgives 2 seconds. In [the run before this one](https://github.com/satanrayshe/splitbrain/actions/runs/51810138047),
two cuts took 2.7 and 2.8 s, and the five forks made from them found their sentinels in TILT and waited about 30 s
before their trials began; a sixth fork waited after an ordinary cut. That run measured the step on the client
machine only, so it does not show how far the servers stepped. Its files are in
[`results/run-51810138047`](results/run-51810138047). Two integration tests keep the finding itself: a fork of an old cut puts all three sentinels in
TILT, a fork of a fresh one does not.

### Counting what was lost

The client inside the cluster adds unique integers to a set through
Sentinel and logs every attempt with its outcome. A write that was acknowledged and is not in the final set is lost.
A universe inherits the history of the cluster it was forked from, so each trial reports what it lost of its own
writes apart from what it lost of the inherited ones.

## What it found

Every number below is from [one run of the experiment workflow](https://github.com/satanrayshe/splitbrain/actions/runs/51813286163)
on GitHub's hosted runners (4 vCPU, 15.6 GiB, kernel 7.0.0-1020-azure, virtax 0.1.21): 17
schedules, 5 runs of each, for each of two Redis configurations. 0 of the 170 trials
could not be run to their end. The files are in [`results/run-51813286163`](results/run-51813286163).

![Acknowledged writes lost against the time the primary was cut off](docs/lost-writes.svg)

### A partition costs every write the old primary acknowledged

The stock settings put no bound on it. With the
primary cut off from its replicas but still reachable by clients, it goes on acknowledging writes that are thrown away
when it rejoins. Cut off for 2 seconds, nothing was lost (0 of 5 runs), because no failover started.
Cut off for 15 seconds, the median loss was 4,937 of 6,572 acknowledged writes
(4,887 to 5,088). With `min-replicas-to-write 1` and `min-replicas-max-lag 2` the primary stops accepting
writes once it has heard nothing from a replica for 2 seconds, and the same 15 second cut cost 539
(432 to 579). The price is service: the clients went 22.8 s without an acknowledged write,
against 0.0 s under the stock settings. In both cases the client stayed with the old primary for as
long as the cut lasted, because the first sentinel it asks is the one on the primary's own machine, which was on the
minority side and still named it. This is the behaviour the
[Redis documentation on Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/)
describes, measured at this write rate.

### A primary that restarts within Sentinel's patience takes the cluster back in time

The servers run with the
stock image's settings, which write a snapshot to disk only now and then. When the primary is killed and comes back
1 second later, before any sentinel has called it down, it comes back with what its last snapshot held (nothing, if
there was none yet), is still the primary, and the replicas copy that. In 5 of 5 runs this lost writes:
a median of 601 of the 1,813 the trial itself had acknowledged, and a median of
4,720 that the cluster had acknowledged before the fork. `min-replicas-to-write` does not help
(5 of 5 runs lost writes with it). Restarting after 10 seconds lost nothing, because by then a replica
had been promoted. The Redis documentation warns about this in its
[notes on replication](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/).

### A 3 second stall makes a failover take half a minute

Two schedules crash the primary in the same way. In the
second, the replicas' machines are paused for 3 seconds and resumed one second before the crash, as a host does when
it snapshots or moves a machine. Their clocks step, their sentinels enter TILT, and nobody acts on the crash until it
ends. The longest time with no acknowledged write was 4.3 s (4.3 to 4.4) for the plain
crash and 30.1 s (30.0 to 30.3) with the stall before it. No write was lost in either. The
cost was the time without service.

### One loss I have not explained

Pulling the primary's network card for 10 seconds (virtax `unplug`, then `plug`) lost writes in
1 of 5 forked runs under stock settings (0 to 491 writes) and in none with the guard.
The earlier run shows the same in one unplug trial and one hibernate trial, and both runs show it in clusters that
were built and never forked, so the fork is not the cause. In each case the lost writes kept in the results file come
from some of the four writer threads, never all, and run from the fault until about 10 seconds after the primary is back.
My reading is that a writer asked the returning primary's own sentinel in the moment before it heard of the failover,
went back to the old primary, and wrote there until Sentinel turned it into a replica. I have not confirmed that from
the client's side.

Stock settings, every schedule:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after |
|---|---|---:|---:|---:|---:|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 452 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2915 | 0.0 (0.0 to 0.0) | r1 5 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 1 of 5 | 0 (0 to 491) | 3121 | 11.4 (10.2 to 11.5) | r2 5 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3260 | 11.5 (11.4 to 11.5) | r2 5 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 601 (599 to 604) | 1813 | 1.1 (1.1 to 1.1) | r1 5 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4863 | 4.3 (4.3 to 4.3) | r2 5 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1191 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1381 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2899 (2859 to 2945) | 4613 | 0.1 (0.0 to 0.1) | r2 4, r3 1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3125 (3103 to 3259) | 4746 | 0.1 (0.0 to 0.1) | r2 2, r3 3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3894 (3876 to 4032) | 5520 | 0.0 (0.0 to 0.1) | r2 1, r3 4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4937 (4887 to 5088) | 6572 | 0.0 (0.0 to 0.1) | r2 3, r3 2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 919 | 2.1 (2.0 to 2.1) | r1 5 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3427 | 6.5 (6.5 to 7.0) | r2 5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3364 | 12.5 (12.4 to 12.5) | r2 5 |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10938 | 4.3 (4.3 to 4.4) | r2 5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5927 | 30.1 (30.0 to 30.3) | r2 5 |

With `min-replicas-to-write 1`, `min-replicas-max-lag 2`:

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after |
|---|---|---:|---:|---:|---:|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 433 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2930 | 0.0 (0.0 to 0.0) | r1 5 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3000 | 11.6 (11.6 to 11.6) | r2 5 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 2981 | 11.6 (11.1 to 11.6) | r2 5 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 603 (601 to 613) | 614 | 6.3 (6.2 to 7.3) | r1 5 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4732 | 4.3 (4.2 to 4.4) | r2 5 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1198 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1391 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 542 (328 to 653) | 2226 | 12.1 (10.2 to 13.4) | r2 4, r3 1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 548 (508 to 590) | 2299 | 13.5 (13.4 to 13.9) | r2 2, r3 3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 594 (465 to 660) | 2185 | 17.3 (16.8 to 17.9) | r2 2, r3 3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 539 (432 to 579) | 2144 | 22.8 (22.6 to 23.8) | r2 3, r3 2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 902 | 2.1 (2.0 to 2.1) | r1 5 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3173 | 6.1 (6.1 to 6.1) | r2 5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3587 | 12.2 (12.2 to 12.3) | r2 4, r3 1 |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11116 | 4.3 (3.5 to 4.4) | r2 5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5963 | 30.4 (29.6 to 31.4) | r2 5 |

"Longest silence" is the longest time, from the start of the trial, in which the clients had no write acknowledged.
In the partition schedules it is near zero under stock settings because the cut-off primary keeps answering. Those
answers are the writes that are lost.

## Fork against build

| | Seconds, median | Range | Runs | What is in it |
|---|---:|---|---:|---|
| Build a cluster for one trial | 12.7 | 12.6 to 12.8 | 10 | four disk copies, four boots, services started, 5 s of writes so there is a history |
| Fork one from a cut just taken | 2.56 | 0.76 to 3.09 | 170 | wait for the points' disks, four copies, four starts from points, re-pointing the overlay |
| Build, without the warm-up | 7.54 | 7.06 to 8.81 | 5 | `splitbrain bench` |
| Fork from a cut already in the pool | 0.85 | 0.66 to 8.05 | 8 | `splitbrain bench` |

In the bench the slowest fork is the first one after the cut (8.05 s here). It is the one that has to
wait until the points' disks can be copied.

The first two rows are from the suite runs, the last two from the bench job of the same workflow run. A forked
universe also starts from the same state as its siblings, which a built one does not.

Memory: with 8 forked universes alive (32 machines of 128 MiB), the host's available memory fell by
66 MiB for each universe of four machines, against 512 MiB of guest memory. This is one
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
runs the integration tests and the default suite, and puts the table on the run's page. It took 8 minutes 4 seconds
from an empty runner in [this run](https://github.com/satanrayshe/splitbrain/actions/runs/51813256536). GitHub's
runners have `/dev/kvm` and a new enough kernel, so virtax's host module builds and loads there.

## Tests

- 120 unit tests of the parts that need no machine: the checker, the schedule language, the overlay's commands, the
  group logic against a fake platform, the reports. `pip install -e ".[dev]" && pytest`.
- 7 integration tests that run on real microVMs in CI (`pytest -m virtax`): a forked cluster keeps its TCP sessions;
  what is written in one universe is in no other; an old cut puts Sentinel in TILT and a fresh one does not; with no
  fault nothing is lost; a cut-off primary loses what it acknowledged alone; a paused primary is replaced.
- CI then runs the whole default suite and fails if a trial breaks or anything is left on the cluster.

## Limits

- Redis with Sentinel is the only system wired in. The group cut, fork, overlay and schedules know
  nothing about Redis; the target is one file ([`targets/redis_sentinel.py`](src/splitbrain/targets/redis_sentinel.py)).
- The checker judges a set: it finds lost and phantom writes. It does not check linearizability.
- Everything here ran on single-node clusters. A cut can be made to outlive its worker (`keep` waits
  for the points to be whole in the pool), but forking on a different worker than the cut was taken on is not tested.
- A fork is visible to the guest: its clock steps by the age of the cut, 0.90 s at the median here. Software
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
