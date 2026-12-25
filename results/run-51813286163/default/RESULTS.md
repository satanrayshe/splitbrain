# redis-sentinel (default), run 1225-161952

## By schedule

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

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 420 | 0 | 0 |  | 0.0 | r1 | 2.36 | 0.68 | 0.1 |
| control | none | 452 | 0 | 0 |  | 0.0 | r1 | 2.08 | 0.77 | 0.2 |
| control | none | 460 | 0 | 0 |  | 0.0 | r1 | 1.98 | 0.88 | 0.2 |
| control | none | 465 | 0 | 0 |  | 0.0 | r1 | 2.06 | 0.88 | 0.2 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 2.26 | 1.26 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2907 | 0 | 0 |  | 0.0 | r1 | 2.21 | 1.20 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2915 | 0 | 0 |  | 0.0 | r1 | 2.20 | 1.16 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2915 | 0 | 0 |  | 0.0 | r1 | 2.32 | 1.12 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2934 | 0 | 0 |  | 0.0 | r1 | 2.25 | 0.87 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2918 | 0 | 0 |  | 0.0 | r1 | 2.24 | 0.85 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3121 | 0 | 0 |  | 11.4 | r2 | 2.29 | 0.85 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3109 | 0 | 0 |  | 11.5 | r2 | 2.43 | 0.73 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3140 | 491 | 0 | 4.0 to 23.4 | 10.2 | r2 | 2.40 | 1.14 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3121 | 0 | 0 |  | 11.5 | r2 | 2.54 | 1.13 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3141 | 0 | 0 |  | 11.4 | r2 | 2.35 | 1.11 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3199 | 0 | 0 |  | 11.4 | r2 | 2.31 | 1.14 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3260 | 0 | 0 |  | 11.5 | r2 | 2.35 | 1.10 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3258 | 0 | 0 |  | 11.4 | r2 | 2.38 | 0.70 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3265 | 0 | 0 |  | 11.5 | r2 | 2.28 | 0.92 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3453 | 0 | 0 |  | 11.5 | r2 | 2.62 | 0.80 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1846 | 599 | 4720 | -28.5 to 3.0 | 1.1 | r1 | 2.44 | 0.76 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1813 | 601 | 4706 | -28.4 to 3.0 | 1.1 | r1 | 2.44 | 0.86 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1836 | 600 | 4705 | -28.7 to 2.9 | 1.1 | r1 | 2.62 | 0.77 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1623 | 604 | 4764 | -28.6 to 3.0 | 1.1 | r1 | 2.54 | 1.14 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1592 | 603 | 7740 | -46.1 to 2.9 | 1.1 | r1 | 2.68 | 1.21 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4684 | 0 | 0 |  | 4.3 | r2 | 2.89 | 1.25 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4880 | 0 | 0 |  | 4.3 | r2 | 2.63 | 1.44 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4935 | 0 | 0 |  | 4.3 | r2 | 2.68 | 1.50 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4683 | 0 | 0 |  | 4.3 | r2 | 2.09 | 0.70 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4863 | 0 | 0 |  | 4.3 | r2 | 2.81 | 1.20 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1200 | 0 | 0 |  | 0.0 | r1 | 2.37 | 1.34 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1190 | 0 | 0 |  | 0.0 | r1 | 2.83 | 0.99 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1191 | 0 | 0 |  | 0.0 | r1 | 2.56 | 0.90 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1191 | 0 | 0 |  | 0.0 | r1 | 2.37 | 0.85 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1184 | 0 | 0 |  | 0.0 | r1 | 2.46 | 0.83 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1362 | 0 | 0 |  | 0.0 | r1 | 2.65 | 1.04 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1377 | 0 | 0 |  | 0.0 | r1 | 2.40 | 0.74 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1394 | 0 | 0 |  | 0.0 | r1 | 2.27 | 0.77 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1381 | 0 | 0 |  | 0.0 | r1 | 2.33 | 0.89 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1389 | 0 | 0 |  | 0.0 | r1 | 2.35 | 0.58 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4599 | 2859 | 0 | 3.0 to 17.8 | 0.1 | r2 | 2.53 | 1.06 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4613 | 2899 | 0 | 2.9 to 18.0 | 0.0 | r3 | 2.25 | 1.05 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4790 | 2945 | 0 | 2.9 to 18.2 | 0.1 | r2 | 2.33 | 0.73 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4372 | 2887 | 0 | 2.9 to 17.9 | 0.1 | r2 | 2.42 | 0.89 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4743 | 2930 | 0 | 3.0 to 18.1 | 0.1 | r2 | 2.84 | 0.97 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4923 | 3259 | 0 | 2.9 to 19.8 | 0.1 | r3 | 2.71 | 1.13 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4729 | 3118 | 0 | 3.0 to 19.1 | 0.1 | r2 | 2.76 | 1.03 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4942 | 3125 | 0 | 3.0 to 19.1 | 0.1 | r3 | 2.64 | 1.29 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4746 | 3198 | 0 | 2.9 to 19.5 | 0.0 | r2 | 2.62 | 0.89 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4733 | 3103 | 0 | 3.0 to 19.1 | 0.1 | r3 | 2.64 | 1.13 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5477 | 3876 | 0 | 3.0 to 23.1 | 0.0 | r3 | 2.52 | 0.89 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5721 | 3886 | 0 | 2.9 to 23.1 | 0.0 | r3 | 2.38 | 0.69 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5520 | 3951 | 0 | 3.0 to 23.4 | 0.0 | r2 | 2.58 | 0.77 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5505 | 3894 | 0 | 2.9 to 23.1 | 0.1 | r3 | 2.60 | 1.00 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5708 | 4032 | 0 | 3.0 to 23.9 | 0.1 | r3 | 2.50 | 0.69 | 0.4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6572 | 4915 | 0 | 3.0 to 28.5 | 0.0 | r3 | 2.83 | 0.98 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6491 | 4887 | 0 | 2.9 to 28.3 | 0.1 | r2 | 2.52 | 0.95 | 0.4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6933 | 5088 | 0 | 2.9 to 29.2 | 0.0 | r2 | 2.69 | 1.08 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6497 | 4937 | 0 | 2.8 to 28.4 | 0.0 | r3 | 2.36 | 0.89 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6626 | 4973 | 0 | 2.9 to 28.7 | 0.0 | r2 | 2.54 | 0.72 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 919 | 0 | 0 |  | 2.1 | r1 | 2.49 | 0.82 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 941 | 0 | 0 |  | 2.1 | r1 | 2.86 | 1.12 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 846 | 0 | 0 |  | 2.1 | r1 | 2.80 | 1.02 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 962 | 0 | 0 |  | 2.1 | r1 | 2.85 | 0.68 | 0.4 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 912 | 0 | 0 |  | 2.0 | r1 | 2.57 | 0.81 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3439 | 0 | 0 |  | 6.5 | r2 | 2.61 | 0.82 | 0.4 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3415 | 0 | 0 |  | 6.5 | r2 | 2.65 | 0.85 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3437 | 0 | 0 |  | 6.5 | r2 | 2.54 | 0.96 | 0.4 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3330 | 0 | 0 |  | 7.0 | r2 | 2.69 | 0.77 | 0.4 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3427 | 0 | 0 |  | 6.5 | r2 | 2.78 | 0.81 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3258 | 0 | 0 |  | 12.5 | r2 | 2.74 | 0.92 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3537 | 0 | 0 |  | 12.4 | r2 | 2.71 | 0.62 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3656 | 0 | 0 |  | 12.5 | r2 | 2.63 | 0.98 | 0.4 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3276 | 0 | 0 |  | 12.4 | r2 | 2.52 | 0.51 | 0.4 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3364 | 0 | 0 |  | 12.5 | r2 | 2.89 | 0.70 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 11017 | 0 | 0 |  | 4.3 | r2 | 2.63 | 0.98 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10922 | 0 | 0 |  | 4.3 | r2 | 2.67 | 0.86 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10888 | 0 | 0 |  | 4.4 | r2 | 2.51 | 0.84 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11082 | 0 | 0 |  | 4.3 | r2 | 2.44 | 0.80 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10938 | 0 | 0 |  | 4.3 | r2 | 2.76 | 1.08 | 0.3 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6180 | 0 | 0 |  | 30.2 | r2 | 2.96 | 0.97 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5770 | 0 | 0 |  | 30.3 | r2 | 2.70 | 1.32 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5927 | 0 | 0 |  | 30.0 | r2 | 2.86 | 0.90 | 0.3 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6172 | 0 | 0 |  | 30.1 | r2 | 2.76 | 0.98 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5912 | 0 | 0 |  | 30.0 | r2 | 0.80 | 0.50 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 394 | 0 | 0 |  | 0.0 | r1 | 12.69 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2899 | 0 | 0 |  | 0.0 | r1 | 12.60 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3368 | 1463 | 0 | 4.0 to 23.8 | 10.6 | r3 | 12.67 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3505 | 496 | 0 | 4.0 to 24.0 | 10.7 | r2 | 12.74 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1761 | 576 | 912 | -4.7 to 3.0 | 1.0 | r1 | 12.64 |  | 0.0 |
