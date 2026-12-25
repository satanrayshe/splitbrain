# redis-sentinel (guarded), run 1225-203613

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 445 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2969 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3327 | 10.7 (10.3 to 10.9) | r2 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 1 of 5 | 0 (0 to 1) | 3488 | 10.3 (10.3 to 11.8) | r2 5 | 0 | r1 1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 632 (619 to 810) | 807 | 6.2 (6.1 to 7.2) | r1 5 | 0 | r1 3316 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4917 | 4.3 (3.8 to 4.4) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1213 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1410 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 574 (372 to 655) | 2253 | 12.1 (10.1 to 12.8) | r2 2, r3 3 | 0 | r1 2671 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 483 (428 to 537) | 2169 | 14.0 (13.3 to 14.3) | r2 4, r3 1 | 0 | r1 2434 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 493 (469 to 564) | 2166 | 17.8 (17.4 to 18.4) | r2 4, r3 1 | 0 | r1 2529 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 513 (391 to 536) | 2130 | 23.7 (23.1 to 24.2) | r2 4, r3 1 | 0 | r1 2476 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 836 | 2.1 (2.1 to 2.1) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3021 | 6.8 (6.8 to 6.8) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3468 | 12.1 (11.8 to 12.1) | r2 4, r3 1 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11123 | 4.3 (3.9 to 4.3) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5922 | 30.1 (29.5 to 31.6) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 587 | 0 | 0 |  | 0.0 | r1 | 1.97 | 1.09 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2969 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.89 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3650 | 0 | 0 |  | 10.3 | r2 | 2.00 | 0.95 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3672 | 0 | 0 |  | 10.3 | r2 | 2.05 | 0.94 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 623 | 619 | 7984 | -44.7 to 3.0 | 6.1 | r1 | 1.85 | 0.96 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4917 | 0 | 0 |  | 4.3 | r2 | 1.82 | 0.95 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1214 | 0 | 0 |  | 0.0 | r1 | 1.77 | 1.02 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1399 | 0 | 0 |  | 0.0 | r1 | 1.92 | 0.94 | 0.0 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2245 | 576 | 0 | 3.0 to 7.9 | 10.1 | r2 | 1.77 | 0.92 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2169 | 537 | 0 | 3.0 to 5.7 | 13.4 | r2 | 1.82 | 1.09 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2164 | 491 | 0 | 3.0 to 5.5 | 18.4 | r3 | 1.71 | 1.03 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2166 | 523 | 0 | 3.0 to 5.6 | 23.4 | r2 | 1.75 | 0.96 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 836 | 0 | 0 |  | 2.1 | r1 | 1.84 | 1.17 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3028 | 0 | 0 |  | 6.8 | r2 | 1.86 | 1.11 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3462 | 0 | 0 |  | 12.1 | r2 | 1.83 | 1.17 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11199 | 0 | 0 |  | 4.3 | r2 | 1.89 | 1.17 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6079 | 0 | 0 |  | 29.5 | r2 | 1.92 | 1.04 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 2.13 | 1.24 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2962 | 0 | 0 |  | 0.0 | r1 | 2.21 | 1.14 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3447 | 0 | 0 |  | 10.3 | r2 | 2.01 | 1.03 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3488 | 1 | 0 | 3.0 to 3.0 | 10.3 | r2 | 1.81 | 1.01 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 830 | 632 | 1518 | -10.4 to 3.0 | 7.2 | r1 | 1.83 | 1.04 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5137 | 0 | 0 |  | 4.3 | r2 | 1.94 | 0.89 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1208 | 0 | 0 |  | 0.0 | r1 | 2.23 | 1.13 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1410 | 0 | 0 |  | 0.0 | r1 | 2.05 | 1.10 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2430 | 574 | 0 | 3.0 to 5.9 | 12.1 | r3 | 2.15 | 1.16 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2064 | 483 | 0 | 3.0 to 5.4 | 14.0 | r2 | 2.27 | 0.99 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2372 | 564 | 0 | 3.0 to 5.9 | 17.4 | r2 | 2.20 | 1.03 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2495 | 536 | 0 | 3.0 to 5.7 | 23.8 | r3 | 2.08 | 1.10 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 1024 | 0 | 0 |  | 2.1 | r1 | 2.04 | 1.08 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8961 | 0 | 0 |  | 6.8 | r2 | 1.98 | 1.03 | 29.6 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3458 | 0 | 0 |  | 12.1 | r2 | 2.06 | 1.01 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10988 | 0 | 0 |  | 4.3 | r2 | 1.99 | 0.98 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5858 | 0 | 0 |  | 29.5 | r2 | 2.10 | 0.88 | 0.1 |
| control | none | 445 | 0 | 0 |  | 0.0 | r1 | 2.07 | 0.93 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2963 | 0 | 0 |  | 0.0 | r1 | 2.08 | 1.06 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3327 | 0 | 0 |  | 10.7 | r2 | 1.90 | 1.26 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2942 | 0 | 0 |  | 10.7 | r2 | 1.95 | 1.03 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 998 | 810 | 4395 | -26.5 to 3.0 | 6.2 | r1 | 2.04 | 1.18 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4950 | 0 | 0 |  | 3.9 | r2 | 2.04 | 1.18 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1387 | 0 | 0 |  | 0.0 | r1 | 2.13 | 0.89 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1386 | 0 | 0 |  | 0.1 | r1 | 1.80 | 1.03 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2253 | 494 | 0 | 3.0 to 5.5 | 12.2 | r3 | 2.14 | 1.27 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2384 | 537 | 0 | 3.0 to 5.7 | 13.3 | r3 | 2.13 | 1.03 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2281 | 469 | 0 | 3.0 to 5.4 | 17.8 | r2 | 1.82 | 1.15 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2130 | 513 | 0 | 3.0 to 5.6 | 23.7 | r2 | 1.88 | 1.03 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 836 | 0 | 0 |  | 2.1 | r1 | 1.80 | 1.11 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3019 | 0 | 0 |  | 6.8 | r2 | 1.87 | 0.97 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3468 | 0 | 0 |  | 11.8 | r2 | 1.89 | 0.99 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11266 | 0 | 0 |  | 3.9 | r2 | 2.14 | 1.00 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6307 | 0 | 0 |  | 30.3 | r2 | 2.17 | 0.99 | 0.1 |
| control | none | 430 | 0 | 0 |  | 0.0 | r1 | 2.09 | 1.18 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 3156 | 0 | 0 |  | 0.0 | r1 | 2.13 | 1.07 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2648 | 0 | 0 |  | 10.9 | r2 | 1.99 | 1.04 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2148 | 0 | 0 |  | 11.8 | r2 | 2.09 | 1.05 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 807 | 632 | 2538 | -15.8 to 3.0 | 6.2 | r1 | 1.95 | 1.06 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4826 | 0 | 0 |  | 3.8 | r2 | 2.01 | 0.94 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1213 | 0 | 0 |  | 0.0 | r1 | 2.16 | 0.86 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1608 | 0 | 0 |  | 0.0 | r1 | 2.04 | 0.89 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2349 | 655 | 0 | 3.0 to 6.3 | 11.9 | r3 | 1.91 | 0.81 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2242 | 449 | 0 | 3.0 to 5.3 | 14.1 | r2 | 2.24 | 1.31 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2129 | 493 | 0 | 2.9 to 5.5 | 17.5 | r2 | 2.06 | 1.40 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2098 | 513 | 0 | 3.0 to 5.6 | 23.1 | r2 | 2.34 | 1.60 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 833 | 0 | 0 |  | 2.1 | r1 | 2.17 | 1.50 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3021 | 0 | 0 |  | 6.8 | r2 | 1.73 | 1.03 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3691 | 0 | 0 |  | 12.1 | r2 | 1.96 | 0.98 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11123 | 0 | 0 |  | 4.3 | r2 | 2.01 | 1.04 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5922 | 0 | 0 |  | 30.1 | r2 | 1.97 | 1.01 | 0.1 |
| control | none | 644 | 0 | 0 |  | 0.0 | r1 | 2.04 | 1.17 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 3163 | 0 | 0 |  | 0.0 | r1 | 2.00 | 1.17 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3027 | 0 | 0 |  | 10.7 | r2 | 1.90 | 1.16 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3745 | 0 | 0 |  | 10.3 | r2 | 1.96 | 1.11 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 723 | 623 | 8497 | -47.8 to 2.9 | 6.3 | r1 | 2.04 | 1.19 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4907 | 0 | 0 |  | 4.4 | r2 | 2.56 | 1.24 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1210 | 0 | 0 |  | 0.0 | r1 | 2.01 | 1.08 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1443 | 0 | 0 |  | 0.0 | r1 | 2.38 | 1.17 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2083 | 372 | 0 | 3.0 to 4.9 | 12.8 | r2 | 2.33 | 1.22 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2053 | 428 | 0 | 3.0 to 5.2 | 14.3 | r2 | 2.22 | 1.07 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2166 | 512 | 0 | 3.0 to 5.6 | 18.2 | r2 | 2.07 | 0.95 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2066 | 391 | 0 | 3.0 to 5.0 | 24.2 | r2 | 2.09 | 0.99 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 828 | 0 | 0 |  | 2.1 | r1 | 2.40 | 1.13 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2976 | 0 | 0 |  | 6.8 | r2 | 2.46 | 1.14 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3470 | 0 | 0 |  | 12.1 | r3 | 2.38 | 1.21 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10901 | 0 | 0 |  | 4.1 | r2 | 2.44 | 1.17 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5784 | 0 | 0 |  | 31.6 | r2 | 0.76 | 0.64 | 0.0 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 392 | 0 | 0 |  | 0.0 | r1 | 11.77 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2933 | 0 | 0 |  | 0.0 | r1 | 11.78 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3420 | 0 | 0 |  | 10.7 | r3 | 11.81 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2605 | 0 | 0 |  | 11.3 | r2 | 11.70 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 592 | 584 | 957 | -4.9 to 3.0 | 7.1 | r1 | 11.77 |  | 0.0 |
