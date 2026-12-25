# redis-sentinel (default), run 1225-210704

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 393 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2650 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 2 of 5 | 0 (0 to 908) | 3116 | 10.8 (10.8 to 10.9) | r2 5 | 674 | r1 1352 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 2 of 5 | 0 (0 to 880) | 3080 | 10.8 (10.2 to 10.8) | r2 5 | 660 | r1 1329 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 552 (504 to 572) | 1505 | 1.1 (1.1 to 1.2) | r1 5 | 0 | r1 2705 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4369 | 4.3 (4.1 to 4.3) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1087 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1240 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2587 (2564 to 2668) | 4061 | 0.1 (0.0 to 0.1) | r2 4, r3 1 | 1876 | r1 12981 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 2864 (2841 to 3000) | 4488 | 0.1 (0.0 to 0.1) | r2 5 | 1823 | r1 14429 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3581 (3469 to 3712) | 5083 | 0.1 (0.0 to 0.1) | r2 3, r3 2 | 1808 | r1 17954 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4472 (4367 to 4638) | 6051 | 0.1 (0.1 to 0.1) | r2 3, r3 2 | 1828 | r1 22448 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 807 | 2.1 (2.0 to 2.1) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 1 of 5 | 0 (0 to 2) | 2792 | 6.7 (6.3 to 6.8) | r2 5 | 0 | r1 2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3077 | 12.1 (12.1 to 12.2) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10011 | 4.1 (3.8 to 4.3) | r2 4, r3 1 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5635 | 30.1 (29.7 to 30.2) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 416 | 0 | 0 |  | 0.0 | r1 | 2.39 | 0.97 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2711 | 0 | 0 |  | 0.0 | r1 | 2.05 | 0.96 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3103 | 0 | 0 |  | 10.8 | r2 | 2.13 | 0.94 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2979 | 0 | 0 |  | 10.8 | r2 | 2.42 | 0.84 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1481 | 572 | 7222 | -45.1 to 2.9 | 1.1 | r1 | 2.27 | 1.04 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4583 | 0 | 0 |  | 4.1 | r2 | 2.36 | 1.03 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1096 | 0 | 0 |  | 0.0 | r1 | 2.37 | 0.97 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1263 | 0 | 0 |  | 0.0 | r1 | 2.18 | 1.03 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4183 | 2564 | 0 | 3.0 to 17.5 | 0.1 | r2 | 2.13 | 0.92 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4366 | 2868 | 0 | 3.0 to 19.2 | 0.1 | r2 | 2.10 | 0.95 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5003 | 3581 | 0 | 3.0 to 23.3 | 0.1 | r2 | 2.27 | 0.96 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6145 | 4524 | 0 | 3.0 to 28.8 | 0.1 | r2 | 2.21 | 0.92 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 807 | 0 | 0 |  | 2.1 | r1 | 2.95 | 1.12 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2792 | 0 | 0 |  | 6.7 | r2 | 2.73 | 1.05 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3343 | 0 | 0 |  | 12.2 | r2 | 2.39 | 1.04 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10360 | 0 | 0 |  | 4.1 | r3 | 2.52 | 1.09 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5777 | 0 | 0 |  | 29.7 | r2 | 2.40 | 1.06 | 0.1 |
| control | none | 423 | 0 | 0 |  | 0.0 | r1 | 2.71 | 1.08 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2687 | 0 | 0 |  | 0.0 | r1 | 2.44 | 1.05 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3462 | 908 | 0 | 4.0 to 24.1 | 10.8 | r2 | 2.23 | 1.06 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3321 | 0 | 0 |  | 10.8 | r2 | 2.78 | 1.05 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1494 | 562 | 2177 | -16.3 to 2.9 | 1.1 | r1 | 2.73 | 1.21 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4504 | 0 | 0 |  | 4.3 | r2 | 2.59 | 1.09 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1104 | 0 | 0 |  | 0.0 | r1 | 2.74 | 1.09 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1292 | 0 | 0 |  | 0.0 | r1 | 2.63 | 1.05 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4061 | 2597 | 0 | 3.0 to 17.8 | 0.0 | r2 | 2.59 | 0.98 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4328 | 2841 | 0 | 3.0 to 19.2 | 0.1 | r2 | 2.52 | 1.05 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5396 | 3712 | 0 | 2.9 to 24.0 | 0.1 | r3 | 2.61 | 1.10 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 11078 | 4638 | 0 | 3.0 to 29.4 | 0.1 | r3 | 2.56 | 0.99 | 29.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5806 | 0 | 0 |  | 2.1 | r1 | 2.50 | 1.08 | 29.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 7789 | 0 | 0 |  | 6.8 | r2 | 2.65 | 1.06 | 29.4 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 7917 | 0 | 0 |  | 12.1 | r2 | 2.48 | 1.04 | 28.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10202 | 0 | 0 |  | 4.2 | r2 | 2.77 | 1.06 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5518 | 0 | 0 |  | 30.1 | r2 | 3.12 | 1.02 | 0.1 |
| control | none | 393 | 0 | 0 |  | 0.0 | r1 | 2.74 | 1.13 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2637 | 0 | 0 |  | 0.0 | r1 | 2.62 | 1.11 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3031 | 0 | 0 |  | 10.8 | r2 | 2.77 | 1.29 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3080 | 0 | 0 |  | 10.8 | r2 | 2.88 | 1.12 | 0.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1601 | 504 | 7753 | -47.6 to 3.0 | 1.1 | r1 | 2.63 | 1.28 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4238 | 0 | 0 |  | 4.3 | r2 | 3.04 | 1.36 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1043 | 0 | 0 |  | 0.0 | r1 | 2.77 | 1.06 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1240 | 0 | 0 |  | 0.0 | r1 | 2.77 | 0.97 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4154 | 2668 | 0 | 3.0 to 18.4 | 0.1 | r2 | 2.50 | 1.01 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4583 | 2856 | 0 | 3.0 to 19.5 | 0.1 | r2 | 2.68 | 1.02 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5229 | 3567 | 0 | 2.9 to 23.2 | 0.0 | r3 | 2.85 | 0.95 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6051 | 4447 | 0 | 2.9 to 28.3 | 0.1 | r2 | 2.72 | 0.99 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 826 | 0 | 0 |  | 2.0 | r1 | 3.06 | 0.98 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2970 | 0 | 0 |  | 6.3 | r2 | 2.44 | 0.85 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3077 | 0 | 0 |  | 12.1 | r2 | 2.85 | 1.25 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10011 | 0 | 0 |  | 4.1 | r2 | 2.59 | 1.18 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5554 | 0 | 0 |  | 30.2 | r2 | 2.65 | 1.15 | 0.2 |
| control | none | 385 | 0 | 0 |  | 0.0 | r1 | 2.69 | 1.16 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2650 | 0 | 0 |  | 0.0 | r1 | 2.59 | 1.06 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3230 | 444 | 0 | 4.0 to 24.0 | 10.8 | r2 | 2.48 | 1.05 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3367 | 880 | 0 | 4.0 to 24.2 | 10.8 | r2 | 2.76 | 1.09 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1648 | 552 | 7658 | -46.9 to 3.0 | 1.1 | r1 | 2.56 | 0.95 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4325 | 0 | 0 |  | 4.3 | r2 | 2.49 | 0.98 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1087 | 0 | 0 |  | 0.0 | r1 | 2.70 | 1.01 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1232 | 0 | 0 |  | 0.0 | r1 | 2.62 | 0.98 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4002 | 2565 | 0 | 3.0 to 17.9 | 0.0 | r2 | 2.59 | 1.11 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4575 | 3000 | 0 | 3.0 to 20.0 | 0.1 | r2 | 2.39 | 0.97 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5083 | 3625 | 0 | 3.0 to 23.6 | 0.1 | r2 | 2.81 | 1.23 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5983 | 4472 | 0 | 2.9 to 28.5 | 0.1 | r3 | 2.57 | 1.33 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 790 | 0 | 0 |  | 2.1 | r1 | 2.69 | 1.14 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2697 | 2 | 0 | 2.9 to 2.9 | 6.7 | r2 | 2.51 | 1.02 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3058 | 0 | 0 |  | 12.1 | r2 | 2.72 | 1.06 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 9951 | 0 | 0 |  | 4.3 | r2 | 2.41 | 1.23 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5635 | 0 | 0 |  | 29.9 | r2 | 2.82 | 1.02 | 0.2 |
| control | none | 373 | 0 | 0 |  | 0.0 | r1 | 2.47 | 1.04 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2525 | 0 | 0 |  | 0.1 | r1 | 2.68 | 1.15 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3116 | 0 | 0 |  | 10.9 | r2 | 2.59 | 1.21 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2995 | 449 | 0 | 4.0 to 23.7 | 10.2 | r2 | 2.90 | 1.38 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1505 | 515 | 4430 | -29.6 to 3.0 | 1.2 | r1 | 2.52 | 0.90 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4369 | 0 | 0 |  | 4.3 | r2 | 2.64 | 0.83 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1017 | 0 | 0 |  | 0.0 | r1 | 2.69 | 0.98 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1150 | 0 | 0 |  | 0.0 | r1 | 2.98 | 0.91 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4053 | 2587 | 0 | 2.9 to 17.8 | 0.1 | r3 | 2.93 | 1.00 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4488 | 2864 | 0 | 3.0 to 19.5 | 0.0 | r2 | 2.60 | 0.91 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 4948 | 3469 | 0 | 3.0 to 23.0 | 0.1 | r2 | 2.97 | 1.00 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5847 | 4367 | 0 | 2.8 to 28.4 | 0.1 | r2 | 2.66 | 0.99 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 748 | 0 | 0 |  | 2.1 | r1 | 2.55 | 1.06 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2752 | 0 | 0 |  | 6.7 | r2 | 2.71 | 1.05 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 2934 | 0 | 0 |  | 12.1 | r2 | 2.57 | 1.14 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10004 | 0 | 0 |  | 3.8 | r2 | 2.64 | 1.04 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5646 | 0 | 0 |  | 30.2 | r2 | 0.93 | 0.61 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 359 | 0 | 0 |  | 0.0 | r1 | 12.12 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2568 | 0 | 0 |  | 0.0 | r1 | 12.21 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2784 | 432 | 0 | 4.0 to 23.6 | 10.5 | r3 | 12.15 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2958 | 882 | 0 | 4.1 to 23.5 | 10.3 | r2 | 12.11 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1390 | 508 | 823 | -4.8 to 3.0 | 1.0 | r1 | 12.21 |  | 0.0 |
