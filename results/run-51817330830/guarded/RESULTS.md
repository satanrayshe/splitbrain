# redis-sentinel (guarded), run 1225-165204

## By schedule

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

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 419 | 0 | 0 |  | 0.0 | r1 | 1.45 | 0.61 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2923 | 0 | 0 |  | 0.0 | r1 | 1.55 | 0.50 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3355 | 0 | 0 |  | 10.8 | r3 | 1.59 | 0.55 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3406 | 0 | 0 |  | 10.8 | r3 | 1.51 | 0.45 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 613 | 605 | 7317 | -40.9 to 2.9 | 6.1 | r1 | 1.54 | 0.58 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4861 | 0 | 0 |  | 4.2 | r3 | 1.61 | 0.58 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1188 | 0 | 0 |  | 0.0 | r1 | 1.61 | 0.54 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1384 | 0 | 0 |  | 0.0 | r1 | 1.64 | 0.72 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2109 | 628 | 0 | 3.0 to 6.2 | 11.5 | r3 | 1.55 | 0.65 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2131 | 528 | 0 | 3.0 to 5.7 | 13.5 | r3 | 1.41 | 0.65 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2069 | 545 | 0 | 2.9 to 5.7 | 17.7 | r3 | 1.64 | 0.70 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2182 | 532 | 0 | 3.0 to 5.7 | 23.2 | r3 | 1.53 | 0.65 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 813 | 0 | 0 |  | 2.5 | r1 | 1.43 | 0.54 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3270 | 0 | 0 |  | 6.3 | r3 | 1.57 | 0.52 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3413 | 0 | 0 |  | 12.8 | r3 | 1.45 | 0.48 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10885 | 0 | 0 |  | 4.1 | r3 | 1.59 | 0.49 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5699 | 0 | 0 |  | 30.0 | r3 | 1.59 | 0.55 | 0.2 |
| control | none | 441 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.58 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2935 | 0 | 0 |  | 0.0 | r1 | 1.62 | 0.57 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2581 | 0 | 0 |  | 11.1 | r3 | 1.52 | 0.55 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2624 | 0 | 0 |  | 11.1 | r3 | 1.34 | 0.50 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 804 | 612 | 249 | -3.4 to 3.0 | 6.1 | r1 | 1.51 | 0.55 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4756 | 0 | 0 |  | 3.9 | r3 | 1.55 | 0.61 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1187 | 0 | 0 |  | 0.0 | r1 | 1.62 | 0.54 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1384 | 0 | 0 |  | 0.0 | r1 | 1.55 | 0.49 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2220 | 576 | 0 | 3.0 to 5.9 | 11.9 | r3 | 1.66 | 0.51 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2136 | 528 | 0 | 3.0 to 5.7 | 13.4 | r3 | 1.51 | 0.53 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2361 | 559 | 0 | 3.0 to 5.8 | 18.2 | r3 | 1.42 | 0.57 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2050 | 395 | 0 | 3.0 to 5.0 | 23.8 | r3 | 1.64 | 0.69 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 812 | 0 | 0 |  | 2.5 | r1 | 1.49 | 0.51 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3082 | 0 | 0 |  | 6.3 | r3 | 1.42 | 0.66 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3402 | 0 | 0 |  | 12.8 | r3 | 1.59 | 0.55 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10888 | 0 | 0 |  | 4.2 | r3 | 1.68 | 0.55 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5714 | 0 | 0 |  | 29.9 | r3 | 1.56 | 0.46 | 0.1 |
| control | none | 427 | 0 | 0 |  | 0.0 | r1 | 1.84 | 0.47 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2931 | 0 | 0 |  | 0.0 | r1 | 1.60 | 0.53 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2570 | 0 | 0 |  | 11.1 | r3 | 1.64 | 0.46 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3606 | 0 | 0 |  | 10.8 | r3 | 1.58 | 0.57 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 794 | 606 | 9806 | -52.8 to 3.0 | 6.2 | r1 | 1.31 | 0.45 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4877 | 0 | 0 |  | 4.3 | r3 | 1.52 | 0.65 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1192 | 0 | 0 |  | 0.0 | r1 | 1.60 | 0.61 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1388 | 0 | 0 |  | 0.0 | r1 | 1.57 | 0.49 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2209 | 500 | 0 | 3.0 to 5.5 | 12.0 | r3 | 1.43 | 0.50 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2350 | 564 | 0 | 3.0 to 5.8 | 13.3 | r3 | 1.54 | 0.50 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2388 | 576 | 0 | 2.9 to 5.9 | 17.1 | r3 | 1.50 | 0.42 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2286 | 476 | 0 | 3.0 to 5.4 | 23.7 | r3 | 1.49 | 0.50 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 808 | 0 | 0 |  | 2.5 | r1 | 1.37 | 0.51 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3267 | 0 | 0 |  | 6.3 | r3 | 1.62 | 0.52 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3210 | 0 | 0 |  | 12.8 | r3 | 1.56 | 0.60 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11085 | 0 | 0 |  | 4.3 | r3 | 1.43 | 0.50 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6031 | 0 | 0 |  | 29.4 | r3 | 1.60 | 0.57 | 0.2 |
| control | none | 426 | 0 | 0 |  | 0.0 | r1 | 1.57 | 0.51 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2930 | 0 | 0 |  | 0.0 | r1 | 1.79 | 0.69 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2596 | 0 | 0 |  | 11.1 | r3 | 1.55 | 0.69 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3417 | 0 | 0 |  | 10.8 | r3 | 1.56 | 0.52 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 780 | 604 | 7081 | -38.5 to 3.0 | 6.2 | r1 | 1.84 | 0.63 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4863 | 0 | 0 |  | 4.3 | r3 | 1.46 | 0.68 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1191 | 0 | 0 |  | 0.0 | r1 | 1.41 | 0.52 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1380 | 0 | 0 |  | 0.0 | r1 | 1.53 | 0.63 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2385 | 567 | 0 | 3.0 to 7.9 | 10.1 | r3 | 1.51 | 0.59 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2309 | 524 | 0 | 3.0 to 5.7 | 13.5 | r3 | 1.71 | 0.56 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2137 | 548 | 0 | 3.0 to 5.8 | 17.4 | r3 | 1.52 | 0.55 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2169 | 520 | 0 | 3.0 to 5.6 | 23.3 | r3 | 1.41 | 0.51 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 809 | 0 | 0 |  | 2.5 | r1 | 1.48 | 0.67 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3259 | 0 | 0 |  | 6.3 | r3 | 1.65 | 0.63 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3414 | 0 | 0 |  | 12.8 | r3 | 1.59 | 0.48 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11119 | 0 | 0 |  | 4.1 | r3 | 1.47 | 0.49 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5790 | 0 | 0 |  | 31.6 | r3 | 1.40 | 0.48 | 0.2 |
| control | none | 420 | 0 | 0 |  | 0.0 | r1 | 1.86 | 0.63 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2931 | 0 | 0 |  | 0.0 | r1 | 1.56 | 0.56 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3563 | 0 | 0 |  | 10.8 | r3 | 1.46 | 0.55 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3601 | 0 | 0 |  | 10.8 | r3 | 1.62 | 0.76 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 782 | 598 | 73 | -2.9 to 3.0 | 6.3 | r1 | 1.99 | 0.56 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4651 | 0 | 0 |  | 4.3 | r3 | 1.76 | 0.50 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1181 | 0 | 0 |  | 0.0 | r1 | 1.76 | 0.49 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1384 | 0 | 0 |  | 0.0 | r1 | 1.69 | 0.68 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2211 | 472 | 0 | 3.0 to 5.4 | 12.0 | r3 | 1.66 | 0.61 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 1880 | 472 | 0 | 3.0 to 5.4 | 13.6 | r3 | 1.71 | 0.59 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2244 | 481 | 0 | 3.0 to 5.4 | 17.6 | r3 | 1.40 | 0.59 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2259 | 518 | 0 | 3.0 to 5.6 | 24.6 | r3 | 1.63 | 0.60 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 808 | 0 | 0 |  | 2.5 | r1 | 1.72 | 0.87 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3086 | 0 | 0 |  | 6.3 | r3 | 1.59 | 0.66 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3250 | 0 | 0 |  | 12.8 | r3 | 1.88 | 0.89 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11018 | 0 | 0 |  | 4.3 | r3 | 1.80 | 0.88 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5752 | 0 | 0 |  | 29.7 | r3 | 0.63 | 0.54 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 388 | 0 | 0 |  | 0.0 | r1 | 11.98 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2896 | 0 | 0 |  | 0.0 | r1 | 12.02 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 1636 | 0 | 0 |  | 20.8 | r2 | 12.03 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2856 | 0 | 0 |  | 11.6 | r2 | 12.04 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 584 | 580 | 932 | -4.8 to 3.0 | 6.1 | r1 | 11.97 |  | 0.0 |
