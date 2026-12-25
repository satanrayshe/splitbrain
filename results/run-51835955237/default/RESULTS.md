# redis-sentinel (default), run 1225-192506

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 431 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2940 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3384 | 11.1 (11.1 to 11.1) | r2 4, r3 1 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3409 | 11.1 (10.5 to 11.1) | r2 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 612 (161 to 804) | 1792 | 1.1 (1.0 to 1.1) | r1 5 | 0 | r1 2795 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4860 | 4.3 (4.2 to 4.3) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1198 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1587 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2874 (2832 to 2885) | 4721 | 0.0 (0.0 to 0.0) | r2 3, r3 2 | 2092 | r1 14332 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3148 (3112 to 3174) | 4732 | 0.0 (0.0 to 0.1) | r2 5 | 1976 | r1 15750 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3916 (3895 to 4016) | 5508 | 0.0 (0.0 to 0.0) | r2 3, r3 2 | 1968 | r1 19718 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 5053 (5035 to 5077) | 6808 | 0.0 (0.0 to 0.0) | r2 5 | 2145 | r1 25277 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 829 | 2.4 (2.4 to 2.4) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3118 | 7.0 (7.0 to 7.0) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3708 | 12.1 (12.1 to 12.1) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11089 | 4.3 (3.7 to 4.3) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 1 of 5 | 0 (0 to 1378) | 5920 | 29.9 (29.4 to 38.5) | r1 1, r2 4 | 0 | r1 1378 |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 449 | 0 | 0 |  | 0.0 | r1 | 1.71 | 0.69 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2945 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.76 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3395 | 0 | 0 |  | 11.1 | r2 | 1.75 | 0.77 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3426 | 0 | 0 |  | 11.1 | r2 | 1.72 | 0.72 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1790 | 612 | 7564 | -42.7 to 3.0 | 1.1 | r1 | 1.75 | 0.64 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4869 | 0 | 0 |  | 4.2 | r2 | 1.84 | 0.60 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1197 | 0 | 0 |  | 0.0 | r1 | 1.85 | 0.70 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1384 | 0 | 0 |  | 0.0 | r1 | 1.81 | 0.63 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4552 | 2874 | 0 | 3.0 to 17.8 | 0.0 | r3 | 1.74 | 0.59 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4932 | 3172 | 0 | 3.0 to 19.3 | 0.0 | r2 | 1.95 | 0.81 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5505 | 3916 | 0 | 3.0 to 23.1 | 0.0 | r2 | 1.80 | 0.69 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6676 | 5077 | 0 | 3.0 to 29.1 | 0.0 | r2 | 1.73 | 0.76 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 829 | 0 | 0 |  | 2.4 | r1 | 1.81 | 0.69 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3310 | 0 | 0 |  | 7.0 | r2 | 1.61 | 0.72 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3507 | 0 | 0 |  | 12.1 | r2 | 1.69 | 0.75 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11084 | 0 | 0 |  | 4.2 | r2 | 1.88 | 0.67 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 2686 | 1378 | 69 | -2.7 to 7.0 | 38.5 | r1 | 1.73 | 0.65 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 1.72 | 0.59 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2940 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.59 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3367 | 0 | 0 |  | 11.1 | r2 | 1.90 | 0.67 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3391 | 0 | 0 |  | 11.1 | r2 | 1.78 | 0.75 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1598 | 161 | 0 | 2.2 to 3.0 | 1.0 | r1 | 1.71 | 0.83 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4855 | 0 | 0 |  | 4.2 | r2 | 1.92 | 0.73 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1197 | 0 | 0 |  | 0.0 | r1 | 1.71 | 0.72 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1591 | 0 | 0 |  | 0.0 | r1 | 1.89 | 0.70 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4736 | 2884 | 0 | 3.0 to 17.9 | 0.0 | r2 | 2.00 | 0.66 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4732 | 3144 | 0 | 3.0 to 19.2 | 0.0 | r2 | 1.89 | 0.66 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5714 | 3994 | 0 | 3.0 to 23.6 | 0.0 | r3 | 1.65 | 0.72 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 7066 | 5060 | 0 | 3.0 to 29.1 | 0.0 | r2 | 1.82 | 0.64 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 1024 | 0 | 0 |  | 2.4 | r1 | 1.83 | 0.67 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3118 | 0 | 0 |  | 7.0 | r2 | 1.79 | 0.75 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3820 | 0 | 0 |  | 12.1 | r2 | 1.60 | 0.67 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11088 | 0 | 0 |  | 4.3 | r2 | 1.67 | 0.90 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5920 | 0 | 0 |  | 30.0 | r2 | 1.64 | 0.76 | 0.1 |
| control | none | 431 | 0 | 0 |  | 0.0 | r1 | 1.75 | 0.80 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2936 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.76 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3392 | 0 | 0 |  | 11.1 | r3 | 1.81 | 0.79 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3433 | 0 | 0 |  | 11.1 | r2 | 1.91 | 0.64 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1792 | 612 | 9256 | -50.2 to 2.9 | 1.1 | r1 | 1.87 | 0.67 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4683 | 0 | 0 |  | 4.3 | r2 | 1.78 | 0.67 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1200 | 0 | 0 |  | 0.0 | r1 | 1.77 | 0.75 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1587 | 0 | 0 |  | 0.0 | r1 | 1.86 | 0.82 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4534 | 2885 | 0 | 3.0 to 17.9 | 0.0 | r3 | 1.82 | 0.86 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4725 | 3174 | 0 | 3.0 to 19.4 | 0.0 | r2 | 1.68 | 0.88 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5508 | 3895 | 0 | 3.0 to 23.0 | 0.0 | r2 | 1.68 | 0.77 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6869 | 5053 | 0 | 3.0 to 29.1 | 0.0 | r2 | 1.90 | 0.76 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 831 | 0 | 0 |  | 2.4 | r1 | 1.76 | 0.75 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3118 | 0 | 0 |  | 7.0 | r2 | 1.74 | 0.81 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3708 | 0 | 0 |  | 12.1 | r2 | 1.84 | 0.74 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11202 | 0 | 0 |  | 3.7 | r2 | 1.71 | 0.85 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6204 | 0 | 0 |  | 29.4 | r2 | 1.81 | 0.68 | 0.1 |
| control | none | 425 | 0 | 0 |  | 0.0 | r1 | 1.83 | 0.67 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2945 | 0 | 0 |  | 0.0 | r1 | 1.90 | 0.77 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3162 | 0 | 0 |  | 11.1 | r2 | 2.12 | 0.82 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3409 | 0 | 0 |  | 11.1 | r2 | 1.97 | 0.78 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1976 | 804 | 6535 | -37.1 to 3.0 | 1.1 | r1 | 1.74 | 0.84 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4864 | 0 | 0 |  | 4.3 | r2 | 1.71 | 0.73 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1201 | 0 | 0 |  | 0.0 | r1 | 1.76 | 0.72 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1587 | 0 | 0 |  | 0.0 | r1 | 1.85 | 0.76 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4721 | 2857 | 0 | 3.0 to 17.8 | 0.0 | r2 | 1.81 | 0.80 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4716 | 3112 | 0 | 3.0 to 19.0 | 0.1 | r2 | 1.99 | 0.69 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5693 | 4016 | 0 | 3.0 to 23.7 | 0.0 | r2 | 1.81 | 0.63 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6683 | 5052 | 0 | 3.0 to 29.1 | 0.0 | r2 | 1.68 | 0.70 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 829 | 0 | 0 |  | 2.4 | r1 | 1.73 | 0.72 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3316 | 0 | 0 |  | 7.0 | r2 | 1.66 | 0.70 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3703 | 0 | 0 |  | 12.1 | r2 | 1.76 | 0.66 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11089 | 0 | 0 |  | 4.3 | r2 | 1.83 | 0.75 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6123 | 0 | 0 |  | 29.9 | r2 | 1.79 | 0.71 | 0.1 |
| control | none | 425 | 0 | 0 |  | 0.0 | r1 | 2.04 | 0.88 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2916 | 0 | 0 |  | 0.0 | r1 | 1.96 | 0.81 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3384 | 0 | 0 |  | 11.1 | r2 | 1.75 | 1.02 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3141 | 0 | 0 |  | 10.5 | r2 | 1.84 | 0.90 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1800 | 606 | 54 | -0.9 to 3.0 | 1.1 | r1 | 2.10 | 0.93 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4860 | 0 | 0 |  | 4.3 | r2 | 1.98 | 0.86 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1198 | 0 | 0 |  | 0.0 | r1 | 2.10 | 0.92 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1398 | 0 | 0 |  | 0.0 | r1 | 2.09 | 0.80 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4748 | 2832 | 0 | 3.0 to 17.6 | 0.0 | r2 | 1.79 | 0.85 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4975 | 3148 | 0 | 3.0 to 19.2 | 0.0 | r2 | 1.70 | 0.70 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5407 | 3897 | 0 | 3.0 to 23.1 | 0.0 | r3 | 1.86 | 0.90 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6808 | 5035 | 0 | 3.0 to 29.0 | 0.0 | r2 | 1.89 | 0.71 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 827 | 0 | 0 |  | 2.4 | r1 | 1.88 | 0.76 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2921 | 0 | 0 |  | 7.0 | r2 | 2.01 | 0.79 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3742 | 0 | 0 |  | 12.1 | r2 | 1.89 | 0.82 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11266 | 0 | 0 |  | 4.3 | r2 | 1.97 | 0.73 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5900 | 0 | 0 |  | 29.8 | r2 | 0.73 | 0.54 | 0.0 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 388 | 0 | 0 |  | 0.0 | r1 | 12.08 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2888 | 0 | 0 |  | 0.0 | r1 | 12.01 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3264 | 493 | 0 | 4.0 to 23.8 | 10.6 | r3 | 12.01 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3327 | 0 | 0 |  | 11.3 | r3 | 12.02 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1740 | 572 | 916 | -4.8 to 3.0 | 1.0 | r1 | 12.02 |  | 0.0 |
