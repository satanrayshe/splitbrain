# splitbrain search: redis-sentinel (default), run s1225-183937

## Where loss begins

Each run narrows an interval with forks of one cut. A failover is a race, so near the threshold a longer
partition can lose nothing where a shorter one lost writes: the last two columns are over every length
the run tried.

| run | narrowed to | rounds | forks | shortest that lost writes | longest that lost none |
|---|---|---:|---:|---:|---:|
| 1 | 3.272 to 3.304 s | 3 | 12 | 3.304 s | 3.368 s |
| 2 | 3.272 to 3.304 s | 3 | 12 | 3.304 s | 3.368 s |
| 3 | 3.4 to 3.432 s | 3 | 12 | 3.432 s | 3.528 s |

## The edge, length by length

Every length forked the same number of times, the lengths taking turns so each cut serves several.

| partition | forks | lost writes in | lost when it lost (median) |
|---:|---:|---:|---:|
| 3.004 s | 8 | 1 | 2,089 |
| 3.141 s | 8 | 2 | 2,094 |
| 3.279 s | 8 | 5 | 2,766 |
| 3.416 s | 8 | 2 | 2,828 |
| 3.553 s | 8 | 3 | 2,884 |
| 3.691 s | 8 | 5 | 2,796 |
| 3.828 s | 8 | 7 | 2,890 |

## Schedules made from seeds

| seed | schedule | lost since the fork |
|---|---|---:|
| 1 | 4 cut r3\|r1,r2; 5 heal | 0 |
| 2 | 4 cut r1\|r2,r3; 6 heal | 0 |
| 3 | 3 crash r3; 7 restart r3 | 0 |
| 4 | 7 cut r2\|r1,r3; 15 heal | 0 |
| 5 | 3 cut r3\|r1,r2; 4 heal; 5 unplug r1; 7 plug r1; 8 unplug r2; 10 plug r2 | 0 |
| 6 | 2 cut r1\|r2,r3; 4 heal; 8 crash r2; 8 unplug r3; 9 plug r3; 12 restart r2 | 0 |
| 7 | 2 cut r1\|r2,r3; 4 pause r2; 14 heal; 16 resume r2 | 0 |
| 8 | 3 unplug r2; 5 plug r2 | 0 |
| 9 | 3 hibernate r3; 4 cut r2\|r1,r3; 5 wake r3; 16 heal | 0 |
| 10 | 2 crash r1; 4 restart r1; 7 hibernate r3; 8 unplug r2; 9 wake r3; 16 plug r2 | 358 |
| 11 | 3 pause r2; 6 unplug r3; 15 resume r2; 18 plug r3 | 0 |
| 12 | 5 pause r2; 5 hibernate r3; 6 resume r2; 9 wake r3 | 0 |
| 13 | 7 pause r2; 7 pause r1; 9 resume r2; 9 resume r1 | 0 |
| 14 | 3 crash r3; 7 restart r3 | 0 |
| 15 | 7 crash r1; 8 restart r1 | 1336 |
| 16 | 2 unplug r3; 5 hibernate r2; 7 wake r2; 10 plug r3 | 0 |

## Shrunk

| seed | lost | as generated | smallest that still lost writes | steps |
|---|---:|---|---|---:|
| 10 | 358 | 2 crash r1; 4 restart r1; 7 hibernate r3; 8 unplug r2; 9 wake r3; 16 plug r2 | 2 crash r1; 3 restart r1 | 3 |
| 15 | 1336 | 7 crash r1; 8 restart r1 | 7 crash r1; 8 restart r1 | 0 |
