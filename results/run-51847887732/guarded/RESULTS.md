# redis-sentinel (guarded), run 1225-210706

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 453 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2953 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3189 | 11.3 (11.3 to 11.3) | r2 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3109 | 11.3 (11.3 to 11.3) | r2 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 619 (116 to 650) | 807 | 7.2 (6.1 to 7.3) | r1 5 | 0 | r1 2639 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4762 | 4.4 (4.3 to 4.4) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1227 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1410 | 0.0 (0.0 to 1.9) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 591 (468 to 619) | 2282 | 11.6 (10.1 to 12.7) | r2 3, r3 2 | 0 | r1 2846 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 456 (425 to 580) | 2252 | 13.9 (13.8 to 14.5) | r2 1, r3 4 | 0 | r1 2389 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 521 (293 to 614) | 2346 | 18.0 (17.1 to 18.8) | r2 3, r3 2 | 0 | r1 2425 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 535 (377 to 635) | 2182 | 22.9 (21.9 to 23.5) | r2 2, r3 3 | 0 | r1 2625 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 932 | 2.1 (2.1 to 2.4) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3470 | 6.1 (6.1 to 8.0) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3374 | 12.2 (12.2 to 12.2) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11109 | 4.3 (4.3 to 4.4) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5940 | 30.1 (29.2 to 30.1) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 452 | 0 | 0 |  | 0.0 | r1 | 2.70 | 1.00 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2975 | 0 | 0 |  | 0.0 | r1 | 2.31 | 0.92 | 0.3 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2946 | 0 | 0 |  | 11.3 | r2 | 2.87 | 0.94 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3266 | 0 | 0 |  | 11.3 | r2 | 2.80 | 0.97 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 672 | 636 | 7921 | -46.7 to 3.0 | 6.1 | r1 | 2.68 | 1.00 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4893 | 0 | 0 |  | 4.4 | r2 | 2.53 | 1.14 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1227 | 0 | 0 |  | 0.0 | r1 | 2.47 | 1.11 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1312 | 0 | 0 |  | 0.0 | r1 | 2.73 | 1.08 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2262 | 591 | 0 | 3.0 to 8.0 | 10.1 | r2 | 2.54 | 0.85 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2075 | 425 | 0 | 2.9 to 5.1 | 13.9 | r3 | 2.98 | 1.09 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2346 | 576 | 0 | 3.0 to 5.9 | 17.6 | r2 | 2.88 | 0.93 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2248 | 601 | 0 | 2.9 to 6.0 | 23.5 | r3 | 2.61 | 0.97 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 932 | 0 | 0 |  | 2.1 | r1 | 2.94 | 1.15 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3470 | 0 | 0 |  | 6.1 | r2 | 2.59 | 1.45 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3374 | 0 | 0 |  | 12.2 | r2 | 2.96 | 1.10 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10964 | 0 | 0 |  | 4.4 | r2 | 2.98 | 1.51 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5952 | 0 | 0 |  | 30.1 | r2 | 3.07 | 1.29 | 0.1 |
| control | none | 459 | 0 | 0 |  | 0.0 | r1 | 3.13 | 1.35 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2957 | 0 | 0 |  | 0.0 | r1 | 3.19 | 1.27 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3198 | 0 | 0 |  | 11.3 | r2 | 2.85 | 1.03 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3109 | 0 | 0 |  | 11.3 | r2 | 2.82 | 1.06 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 848 | 650 | 3164 | -20.7 to 2.8 | 7.2 | r1 | 3.00 | 0.99 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4739 | 0 | 0 |  | 4.4 | r2 | 2.81 | 1.07 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1235 | 0 | 0 |  | 0.0 | r1 | 2.85 | 1.05 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6898 | 0 | 0 |  | 0.0 | r1 | 3.24 | 1.48 | 29.0 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2282 | 619 | 0 | 3.0 to 7.8 | 10.2 | r3 | 3.13 | 1.47 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2315 | 456 | 0 | 3.0 to 5.4 | 13.9 | r3 | 2.98 | 1.44 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 7611 | 293 | 0 | 2.9 to 4.5 | 18.8 | r2 | 3.02 | 1.40 | 28.9 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 1966 | 377 | 0 | 3.0 to 4.9 | 23.5 | r2 | 2.94 | 1.08 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 6254 | 0 | 0 |  | 2.1 | r1 | 2.66 | 1.39 | 27.8 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8497 | 0 | 0 |  | 6.1 | r2 | 2.77 | 1.52 | 27.7 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3346 | 0 | 0 |  | 12.2 | r2 | 2.83 | 1.01 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11109 | 0 | 0 |  | 4.3 | r2 | 2.71 | 1.11 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6104 | 0 | 0 |  | 29.2 | r2 | 2.82 | 0.93 | 0.1 |
| control | none | 436 | 0 | 0 |  | 0.0 | r1 | 2.94 | 1.09 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2943 | 0 | 0 |  | 0.0 | r1 | 3.06 | 0.94 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3189 | 0 | 0 |  | 11.3 | r2 | 3.05 | 1.13 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2890 | 0 | 0 |  | 11.3 | r2 | 3.19 | 1.08 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 807 | 618 | 408 | -6.8 to 2.9 | 7.3 | r1 | 3.19 | 1.04 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4762 | 0 | 0 |  | 4.4 | r2 | 2.91 | 1.05 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1207 | 0 | 0 |  | 0.0 | r1 | 2.85 | 1.20 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1410 | 0 | 0 |  | 0.0 | r1 | 3.11 | 1.25 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2336 | 468 | 0 | 3.0 to 5.4 | 12.7 | r2 | 3.06 | 1.41 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2252 | 497 | 0 | 3.0 to 5.6 | 14.1 | r2 | 2.88 | 1.11 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 7721 | 614 | 0 | 3.0 to 6.2 | 17.1 | r3 | 3.03 | 1.64 | 28.8 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2078 | 477 | 0 | 3.0 to 5.5 | 22.9 | r2 | 3.15 | 1.27 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 6294 | 0 | 0 |  | 2.1 | r1 | 3.19 | 1.47 | 27.9 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3603 | 0 | 0 |  | 6.1 | r2 | 3.09 | 1.12 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3349 | 0 | 0 |  | 12.2 | r2 | 3.22 | 1.21 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11219 | 0 | 0 |  | 4.3 | r2 | 3.09 | 1.20 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5723 | 0 | 0 |  | 30.1 | r2 | 3.13 | 1.32 | 0.1 |
| control | none | 466 | 0 | 0 |  | 0.0 | r1 | 3.06 | 1.33 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2953 | 0 | 0 |  | 0.0 | r1 | 3.24 | 1.60 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3031 | 0 | 0 |  | 11.3 | r2 | 3.03 | 1.60 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 8541 | 0 | 0 |  | 11.3 | r2 | 3.11 | 1.54 | 28.8 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 6316 | 116 | 0 | 2.4 to 3.0 | 7.3 | r1 | 3.27 | 1.76 | 28.9 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4927 | 0 | 0 |  | 4.3 | r2 | 2.99 | 1.55 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6567 | 0 | 0 |  | 0.0 | r1 | 2.76 | 1.21 | 28.5 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6380 | 0 | 0 |  | 1.9 | r1 | 3.47 | 1.26 | 28.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2512 | 610 | 0 | 2.9 to 6.1 | 11.6 | r3 | 2.99 | 1.39 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2149 | 431 | 0 | 2.9 to 5.1 | 14.5 | r3 | 2.96 | 1.16 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2179 | 421 | 0 | 3.0 to 5.2 | 18.3 | r3 | 3.32 | 1.43 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2299 | 635 | 0 | 3.0 to 6.3 | 21.9 | r3 | 3.29 | 1.01 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 824 | 0 | 0 |  | 2.4 | r1 | 3.03 | 1.15 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3401 | 0 | 0 |  | 6.1 | r2 | 3.15 | 1.30 | 0.5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3415 | 0 | 0 |  | 12.2 | r2 | 3.17 | 0.92 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10874 | 0 | 0 |  | 4.3 | r2 | 3.18 | 1.00 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5833 | 0 | 0 |  | 29.6 | r2 | 3.05 | 1.24 | 0.3 |
| control | none | 453 | 0 | 0 |  | 0.0 | r1 | 3.13 | 1.24 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2915 | 0 | 0 |  | 0.0 | r1 | 3.42 | 0.95 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 8503 | 0 | 0 |  | 11.3 | r2 | 3.17 | 1.18 | 28.3 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2802 | 0 | 0 |  | 11.3 | r2 | 3.58 | 1.15 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 723 | 619 | 1669 | -13.4 to 2.9 | 6.4 | r1 | 3.40 | 0.91 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4666 | 0 | 0 |  | 4.4 | r2 | 3.05 | 1.39 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1221 | 0 | 0 |  | 0.0 | r1 | 3.28 | 0.87 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1398 | 0 | 0 |  | 0.0 | r1 | 3.21 | 1.08 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2258 | 558 | 0 | 3.0 to 5.9 | 12.0 | r2 | 3.24 | 1.11 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2450 | 580 | 0 | 3.0 to 6.0 | 13.8 | r3 | 2.93 | 1.08 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2102 | 521 | 0 | 3.0 to 5.7 | 18.0 | r2 | 3.24 | 1.08 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2182 | 535 | 0 | 3.0 to 5.8 | 22.3 | r3 | 2.92 | 1.04 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 869 | 0 | 0 |  | 2.1 | r1 | 3.33 | 1.21 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3162 | 0 | 0 |  | 8.0 | r2 | 3.66 | 1.19 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3473 | 0 | 0 |  | 12.2 | r2 | 3.33 | 1.39 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 16405 | 0 | 0 |  | 4.3 | r2 | 3.32 | 1.29 | 27.9 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5940 | 0 | 0 |  | 30.1 | r2 | 1.14 | 0.77 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 396 | 0 | 0 |  | 0.0 | r1 | 12.55 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2920 | 0 | 0 |  | 0.0 | r1 | 12.70 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2984 | 0 | 0 |  | 11.3 | r2 | 12.68 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3036 | 0 | 0 |  | 11.0 | r3 | 12.73 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 590 | 580 | 924 | -4.8 to 3.0 | 6.1 | r1 | 12.62 |  | 0.0 |
