# redis-sentinel (default), run 1225-183930

## By schedule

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

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 385 | 0 | 0 |  | 0.0 | r1 | 2.63 | 1.16 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2697 | 0 | 0 |  | 0.0 | r1 | 2.54 | 0.78 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2669 | 0 | 0 |  | 12.1 | r3 | 2.74 | 1.02 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2916 | 0 | 0 |  | 12.1 | r3 | 2.88 | 0.85 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1437 | 543 | 7389 | -46.2 to 3.0 | 1.1 | r1 | 2.52 | 1.18 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4440 | 0 | 0 |  | 3.9 | r3 | 2.54 | 1.20 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1080 | 0 | 0 |  | 0.0 | r1 | 2.34 | 1.07 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1245 | 0 | 0 |  | 0.0 | r1 | 2.20 | 1.25 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4205 | 2628 | 0 | 3.0 to 17.7 | 0.1 | r3 | 2.56 | 1.05 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4364 | 2916 | 0 | 3.0 to 19.3 | 0.1 | r3 | 2.39 | 1.00 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5043 | 3627 | 0 | 3.0 to 23.3 | 0.1 | r3 | 2.36 | 1.15 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5958 | 4496 | 0 | 3.0 to 28.6 | 0.1 | r3 | 2.48 | 1.15 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 779 | 0 | 0 |  | 2.3 | r1 | 2.08 | 0.79 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2947 | 0 | 0 |  | 6.1 | r3 | 2.41 | 0.99 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3251 | 0 | 0 |  | 12.1 | r3 | 2.40 | 0.86 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10192 | 0 | 0 |  | 4.4 | r3 | 2.51 | 0.88 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5837 | 0 | 0 |  | 29.4 | r3 | 2.52 | 1.00 | 0.1 |
| control | none | 377 | 0 | 0 |  | 0.0 | r1 | 2.47 | 0.94 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2669 | 0 | 0 |  | 0.0 | r1 | 2.37 | 1.04 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2688 | 0 | 0 |  | 12.1 | r3 | 2.51 | 1.04 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2998 | 0 | 0 |  | 10.6 | r3 | 2.49 | 0.98 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1646 | 511 | 1450 | -11.6 to 3.0 | 1.1 | r1 | 2.67 | 1.04 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4497 | 0 | 0 |  | 4.4 | r3 | 2.38 | 1.04 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1039 | 0 | 0 |  | 0.1 | r1 | 2.48 | 1.02 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1241 | 0 | 0 |  | 0.0 | r1 | 2.58 | 1.00 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4145 | 2643 | 0 | 3.0 to 17.8 | 0.0 | r3 | 2.50 | 0.97 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4358 | 2945 | 0 | 3.0 to 19.5 | 0.1 | r3 | 2.45 | 0.98 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5135 | 3618 | 0 | 3.0 to 23.5 | 0.1 | r3 | 2.44 | 0.79 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6161 | 4620 | 0 | 3.0 to 28.8 | 0.1 | r3 | 2.23 | 1.06 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 783 | 0 | 0 |  | 2.3 | r1 | 2.51 | 0.94 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2952 | 0 | 0 |  | 6.1 | r3 | 2.27 | 1.02 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3021 | 0 | 0 |  | 12.1 | r3 | 2.48 | 0.88 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10116 | 0 | 0 |  | 4.3 | r3 | 2.90 | 0.99 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5712 | 0 | 0 |  | 29.8 | r3 | 2.62 | 0.92 | 0.2 |
| control | none | 392 | 0 | 0 |  | 0.0 | r1 | 2.81 | 0.99 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2671 | 0 | 0 |  | 0.0 | r1 | 2.65 | 0.95 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2840 | 0 | 0 |  | 12.1 | r3 | 2.83 | 1.26 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3303 | 929 | 0 | 4.0 to 24.1 | 10.4 | r3 | 3.11 | 1.29 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1587 | 483 | 1091 | -10.0 to 3.0 | 1.1 | r1 | 2.90 | 1.24 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4442 | 0 | 0 |  | 4.3 | r3 | 2.67 | 1.21 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1023 | 0 | 0 |  | 0.0 | r1 | 2.44 | 0.99 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 4124 | 1935 | 0 | 6.8 to 17.8 | 0.0 | r3 | 2.59 | 0.98 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4118 | 2612 | 0 | 3.0 to 17.9 | 0.0 | r3 | 2.41 | 1.07 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4539 | 2974 | 0 | 3.0 to 19.9 | 0.0 | r3 | 2.48 | 1.01 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5028 | 3582 | 0 | 2.9 to 23.1 | 0.1 | r3 | 2.94 | 1.18 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5920 | 4580 | 0 | 2.9 to 28.7 | 0.1 | r3 | 2.74 | 1.06 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 764 | 0 | 0 |  | 2.3 | r1 | 2.83 | 1.14 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2945 | 0 | 0 |  | 6.2 | r3 | 2.66 | 1.08 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3156 | 0 | 0 |  | 12.1 | r3 | 2.46 | 1.01 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10118 | 0 | 0 |  | 3.7 | r3 | 2.50 | 1.10 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5389 | 0 | 0 |  | 30.2 | r3 | 2.56 | 1.03 | 0.1 |
| control | none | 339 | 0 | 0 |  | 0.1 | r1 | 2.84 | 1.03 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2644 | 0 | 0 |  | 0.0 | r1 | 2.42 | 0.98 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2922 | 0 | 0 |  | 12.1 | r3 | 2.69 | 1.04 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2940 | 0 | 0 |  | 12.1 | r3 | 2.56 | 1.01 | 0.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1596 | 496 | 910 | -9.1 to 3.0 | 1.1 | r1 | 2.71 | 0.99 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4429 | 0 | 0 |  | 4.3 | r3 | 2.64 | 1.10 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1046 | 0 | 0 |  | 0.0 | r1 | 2.63 | 1.14 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1225 | 0 | 0 |  | 0.0 | r1 | 2.63 | 1.06 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4037 | 2622 | 0 | 3.0 to 18.3 | 0.1 | r3 | 2.60 | 1.12 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4572 | 2928 | 0 | 3.0 to 19.7 | 0.1 | r3 | 2.57 | 0.88 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5069 | 3590 | 0 | 3.0 to 23.5 | 0.0 | r3 | 2.65 | 0.97 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5840 | 4433 | 0 | 3.0 to 28.2 | 0.0 | r3 | 2.51 | 0.95 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 745 | 0 | 0 |  | 2.4 | r1 | 2.44 | 1.06 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3058 | 0 | 0 |  | 6.1 | r3 | 2.47 | 1.02 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 2929 | 0 | 0 |  | 12.2 | r3 | 2.82 | 0.89 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 9844 | 0 | 0 |  | 4.3 | r3 | 2.96 | 0.85 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5591 | 0 | 0 |  | 30.1 | r3 | 2.78 | 0.82 | 0.1 |
| control | none | 346 | 0 | 0 |  | 0.0 | r1 | 2.77 | 1.19 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2576 | 0 | 0 |  | 0.0 | r1 | 2.80 | 1.20 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2644 | 0 | 0 |  | 12.1 | r3 | 2.68 | 1.10 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2471 | 0 | 0 |  | 12.1 | r3 | 2.55 | 1.22 | 0.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1404 | 445 | 7829 | -50.9 to 3.0 | 1.2 | r1 | 2.65 | 1.05 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4190 | 0 | 0 |  | 4.3 | r3 | 2.86 | 0.96 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 967 | 0 | 0 |  | 0.0 | r1 | 2.98 | 1.14 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 3828 | 1837 | 0 | 6.5 to 17.5 | 0.1 | r3 | 2.99 | 1.04 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4026 | 2619 | 0 | 3.0 to 18.0 | 0.1 | r3 | 2.93 | 1.17 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4486 | 2859 | 0 | 3.0 to 19.4 | 0.1 | r3 | 2.54 | 1.21 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5069 | 3651 | 0 | 2.9 to 23.9 | 0.1 | r3 | 2.74 | 1.21 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5626 | 4326 | 0 | 3.0 to 28.3 | 0.0 | r3 | 3.00 | 1.10 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 664 | 0 | 0 |  | 2.4 | r1 | 3.04 | 1.34 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3026 | 0 | 0 |  | 6.2 | r3 | 3.06 | 1.05 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 2950 | 0 | 0 |  | 12.1 | r3 | 3.38 | 1.16 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10290 | 0 | 0 |  | 3.5 | r3 | 2.74 | 1.21 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5431 | 0 | 0 |  | 30.3 | r3 | 0.89 | 0.62 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 360 | 0 | 0 |  | 0.0 | r1 | 12.21 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2638 | 0 | 0 |  | 0.0 | r1 | 12.19 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3072 | 467 | 0 | 4.0 to 23.9 | 10.2 | r2 | 12.31 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3267 | 1386 | 0 | 4.0 to 23.9 | 10.4 | r2 | 12.16 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1590 | 518 | 788 | -4.7 to 3.0 | 1.0 | r1 | 12.20 |  | 0.0 |
