# redis-sentinel (guarded), run 1225-161922

## By schedule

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

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 433 | 0 | 0 |  | 0.0 | r1 | 2.23 | 0.95 | 0.1 |
| control | none | 442 | 0 | 0 |  | 0.0 | r1 | 2.17 | 0.78 | 0.2 |
| control | none | 431 | 0 | 0 |  | 0.0 | r1 | 2.24 | 0.80 | 0.2 |
| control | none | 426 | 0 | 0 |  | 0.0 | r1 | 2.56 | 0.78 | 0.1 |
| control | none | 434 | 0 | 0 |  | 0.0 | r1 | 2.16 | 0.90 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2925 | 0 | 0 |  | 0.0 | r1 | 2.46 | 0.77 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2939 | 0 | 0 |  | 0.0 | r1 | 2.38 | 0.93 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2927 | 0 | 0 |  | 0.0 | r1 | 2.37 | 0.81 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2931 | 0 | 0 |  | 0.0 | r1 | 2.51 | 0.90 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2930 | 0 | 0 |  | 0.0 | r1 | 2.34 | 0.98 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3000 | 0 | 0 |  | 11.6 | r2 | 2.32 | 1.01 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2818 | 0 | 0 |  | 11.6 | r2 | 2.31 | 0.95 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3019 | 0 | 0 |  | 11.6 | r2 | 2.37 | 0.74 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3034 | 0 | 0 |  | 11.6 | r2 | 2.58 | 0.89 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2853 | 0 | 0 |  | 11.6 | r2 | 2.35 | 1.05 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2896 | 0 | 0 |  | 11.6 | r2 | 2.34 | 0.72 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3493 | 0 | 0 |  | 11.1 | r2 | 2.48 | 0.77 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2966 | 0 | 0 |  | 11.6 | r2 | 2.68 | 0.81 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3006 | 0 | 0 |  | 11.6 | r2 | 2.38 | 0.73 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2981 | 0 | 0 |  | 11.6 | r2 | 2.31 | 0.70 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 612 | 601 | 5582 | -32.3 to 2.9 | 6.3 | r1 | 2.44 | 0.81 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 636 | 613 | 5525 | -32.8 to 2.9 | 7.3 | r1 | 2.62 | 0.95 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 614 | 602 | 5484 | -32.6 to 2.9 | 6.3 | r1 | 2.37 | 0.80 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 615 | 603 | 5523 | -32.6 to 2.9 | 6.2 | r1 | 2.56 | 0.81 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 607 | 603 | 8471 | -49.3 to 2.9 | 6.2 | r1 | 2.65 | 1.06 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4695 | 0 | 0 |  | 4.3 | r2 | 2.60 | 1.32 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4732 | 0 | 0 |  | 4.2 | r2 | 2.61 | 1.21 | 0.3 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4710 | 0 | 0 |  | 4.3 | r2 | 3.00 | 1.21 | 0.3 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4897 | 0 | 0 |  | 4.4 | r2 | 2.51 | 0.73 | 0.3 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4892 | 0 | 0 |  | 4.4 | r2 | 2.50 | 0.67 | 0.4 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1204 | 0 | 0 |  | 0.0 | r1 | 2.39 | 0.84 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1216 | 0 | 0 |  | 0.0 | r1 | 2.50 | 0.95 | 0.4 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1132 | 0 | 0 |  | 0.0 | r1 | 2.89 | 1.38 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1198 | 0 | 0 |  | 0.0 | r1 | 3.06 | 1.07 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1193 | 0 | 0 |  | 0.0 | r1 | 2.53 | 1.16 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1376 | 0 | 0 |  | 0.0 | r1 | 2.83 | 1.29 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1391 | 0 | 0 |  | 0.0 | r1 | 2.26 | 0.80 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1385 | 0 | 0 |  | 0.0 | r1 | 2.42 | 0.94 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1395 | 0 | 0 |  | 0.0 | r1 | 2.58 | 0.98 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1393 | 0 | 0 |  | 0.0 | r1 | 2.70 | 0.74 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 1978 | 328 | 0 | 2.8 to 4.5 | 13.4 | r2 | 2.83 | 1.43 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2226 | 542 | 0 | 2.7 to 5.5 | 12.1 | r2 | 2.50 | 0.99 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2418 | 608 | 0 | 2.9 to 8.1 | 10.2 | r2 | 2.49 | 0.87 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2342 | 653 | 0 | 2.8 to 6.2 | 11.5 | r3 | 2.71 | 1.01 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 1846 | 356 | 0 | 3.0 to 4.8 | 13.0 | r2 | 2.80 | 1.02 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2358 | 526 | 0 | 3.0 to 5.7 | 13.5 | r3 | 2.78 | 1.10 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2173 | 508 | 0 | 3.0 to 5.6 | 13.4 | r2 | 2.73 | 0.97 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2299 | 548 | 0 | 2.9 to 5.7 | 13.6 | r2 | 2.60 | 1.23 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2257 | 580 | 0 | 3.0 to 6.0 | 13.9 | r3 | 2.79 | 0.87 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2338 | 590 | 0 | 2.8 to 5.9 | 13.5 | r3 | 2.42 | 0.79 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2152 | 526 | 0 | 3.0 to 5.7 | 17.5 | r3 | 2.42 | 1.27 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2185 | 607 | 0 | 2.9 to 6.0 | 17.3 | r2 | 2.51 | 0.97 | 0.5 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2063 | 465 | 0 | 2.9 to 5.3 | 17.9 | r2 | 2.77 | 0.80 | 0.4 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2200 | 594 | 0 | 2.9 to 6.0 | 17.3 | r3 | 2.71 | 0.72 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2261 | 660 | 0 | 2.9 to 6.4 | 16.8 | r3 | 2.94 | 0.89 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2174 | 509 | 0 | 3.0 to 5.6 | 22.8 | r2 | 2.73 | 0.89 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2311 | 432 | 0 | 2.9 to 5.1 | 23.8 | r3 | 2.65 | 0.71 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2107 | 539 | 0 | 2.9 to 5.7 | 23.8 | r3 | 2.29 | 0.90 | 0.4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2144 | 561 | 0 | 3.0 to 5.9 | 22.6 | r2 | 2.49 | 0.81 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2093 | 579 | 0 | 3.0 to 5.9 | 22.6 | r2 | 2.59 | 1.10 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 888 | 0 | 0 |  | 2.1 | r1 | 2.58 | 1.24 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 903 | 0 | 0 |  | 2.1 | r1 | 2.71 | 1.16 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 902 | 0 | 0 |  | 2.1 | r1 | 2.68 | 0.53 | 0.4 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 917 | 0 | 0 |  | 2.1 | r1 | 2.61 | 0.99 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 893 | 0 | 0 |  | 2.0 | r1 | 2.63 | 0.99 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3172 | 0 | 0 |  | 6.1 | r2 | 2.46 | 1.03 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3390 | 0 | 0 |  | 6.1 | r2 | 2.82 | 0.79 | 0.4 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3201 | 0 | 0 |  | 6.1 | r2 | 2.65 | 0.87 | 0.4 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3159 | 0 | 0 |  | 6.1 | r2 | 2.68 | 1.26 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3173 | 0 | 0 |  | 6.1 | r2 | 2.93 | 1.17 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3608 | 0 | 0 |  | 12.2 | r2 | 2.90 | 0.87 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3633 | 0 | 0 |  | 12.2 | r2 | 2.32 | 1.17 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3583 | 0 | 0 |  | 12.3 | r3 | 2.80 | 1.36 | 0.4 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3563 | 0 | 0 |  | 12.3 | r2 | 3.09 | 1.33 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3587 | 0 | 0 |  | 12.2 | r2 | 2.84 | 1.22 | 0.4 |
| crash-primary | 7 crash r1; 45 restart r1 | 10849 | 0 | 0 |  | 4.3 | r2 | 2.75 | 1.50 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 11405 | 0 | 0 |  | 3.7 | r2 | 2.52 | 0.86 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10936 | 0 | 0 |  | 4.3 | r2 | 2.92 | 1.12 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11427 | 0 | 0 |  | 3.5 | r2 | 3.00 | 0.93 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 11116 | 0 | 0 |  | 4.4 | r2 | 2.80 | 0.80 | 0.3 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6138 | 0 | 0 |  | 31.3 | r2 | 2.80 | 0.78 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5620 | 0 | 0 |  | 31.4 | r2 | 2.73 | 0.78 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6253 | 0 | 0 |  | 29.6 | r2 | 3.09 | 0.97 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5869 | 0 | 0 |  | 30.4 | r2 | 2.51 | 1.03 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5963 | 0 | 0 |  | 29.8 | r2 | 0.76 | 0.58 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 382 | 0 | 0 |  | 0.0 | r1 | 12.63 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2884 | 0 | 0 |  | 0.0 | r1 | 12.80 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2918 | 0 | 0 |  | 11.0 | r2 | 12.56 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2192 | 0 | 0 |  | 11.0 | r3 | 12.68 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 593 | 580 | 920 | -4.8 to 3.0 | 7.1 | r1 | 12.55 |  | 0.0 |
