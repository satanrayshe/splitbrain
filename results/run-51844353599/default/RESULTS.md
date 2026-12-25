# redis-sentinel (default), run 1225-203638

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 492 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2952 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 2 of 5 | 0 (0 to 498) | 3220 | 10.3 (10.3 to 10.4) | r2 5 | 493 | r1 988 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 2 of 5 | 0 (0 to 501) | 3475 | 10.5 (10.4 to 10.8) | r2 5 | 488 | r1 983 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 626 (589 to 5885) | 1759 | 1.2 (1.1 to 1.3) | r1 5 | 0 | r1 9147 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5250 | 4.3 (3.8 to 4.3) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 6435 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1406 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2849 (2813 to 2921) | 9641 | 0.0 (0.0 to 0.1) | r2 5 | 2084 | r1 14266 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3163 (3067 to 3269) | 10159 | 0.1 (0.0 to 0.1) | r2 2, r3 3 | 2006 | r1 15820 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3899 (3852 to 4001) | 10871 | 0.0 (0.0 to 0.1) | r2 3, r3 2 | 1957 | r1 19523 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4956 (4848 to 5071) | 6681 | 0.0 (0.0 to 0.1) | r2 3, r3 2 | 2052 | r1 24700 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 924 | 2.1 (2.1 to 2.1) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 4 (1 broken) | 0 of 4 | 0 (0 to 0) | 3258 | 6.7 (6.5 to 6.8) | r2 4 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3611 | 13.2 (12.1 to 13.2) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11086 | 4.2 (4.0 to 4.4) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 6097 | 30.0 (29.5 to 30.3) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 492 | 0 | 0 |  | 0.0 | r1 | 2.50 | 1.03 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2954 | 0 | 0 |  | 0.0 | r1 | 3.00 | 0.78 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3442 | 490 | 0 | 4.0 to 23.4 | 10.3 | r2 | 3.10 | 0.95 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3466 | 0 | 0 |  | 10.4 | r2 | 3.29 | 1.25 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1584 | 616 | 7814 | -47.9 to 2.9 | 1.1 | r1 | 2.70 | 1.14 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4649 | 0 | 0 |  | 4.3 | r2 | 3.00 | 1.08 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1200 | 0 | 0 |  | 0.0 | r1 | 2.87 | 1.19 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1397 | 0 | 0 |  | 0.0 | r1 | 2.67 | 1.04 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4747 | 2857 | 0 | 3.0 to 17.9 | 0.1 | r2 | 3.20 | 1.31 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 10409 | 3149 | 0 | 3.2 to 19.5 | 0.1 | r2 | 2.98 | 1.42 | 28.8 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5713 | 3853 | 0 | 3.0 to 23.1 | 0.0 | r3 | 2.82 | 1.15 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6439 | 4848 | 0 | 3.0 to 28.3 | 0.0 | r2 | 3.11 | 1.50 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 933 | 0 | 0 |  | 2.1 | r1 | 2.85 | 1.03 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3264 | 0 | 0 |  | 6.7 | r2 | 2.94 | 1.08 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3472 | 0 | 0 |  | 13.2 | r2 | 2.87 | 1.10 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11152 | 0 | 0 |  | 4.0 | r2 | 3.04 | 1.15 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6097 | 0 | 0 |  | 30.3 | r2 | 2.90 | 0.95 | 0.2 |
| control | none | 462 | 0 | 0 |  | 0.0 | r1 | 2.85 | 0.95 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2950 | 0 | 0 |  | 0.0 | r1 | 2.78 | 1.06 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3187 | 498 | 0 | 4.1 to 23.6 | 10.3 | r2 | 2.91 | 0.95 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 8856 | 501 | 0 | 4.0 to 24.1 | 10.7 | r2 | 3.33 | 1.32 | 28.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1623 | 626 | 6958 | -40.0 to 3.0 | 1.2 | r1 | 2.98 | 1.56 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 10260 | 0 | 0 |  | 4.3 | r2 | 3.42 | 1.46 | 28.0 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6745 | 0 | 0 |  | 0.0 | r1 | 3.20 | 1.34 | 29.0 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1388 | 0 | 0 |  | 0.0 | r1 | 3.04 | 1.05 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 9943 | 2849 | 0 | 3.0 to 17.7 | 0.0 | r2 | 3.46 | 1.78 | 28.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 10323 | 3163 | 0 | 3.0 to 19.3 | 0.1 | r3 | 3.51 | 1.69 | 28.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 10871 | 3918 | 0 | 3.0 to 23.3 | 0.1 | r2 | 3.60 | 1.76 | 28.0 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6562 | 4857 | 0 | 3.0 to 28.2 | 0.1 | r2 | 2.97 | 1.09 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 923 | 0 | 0 |  | 2.1 | r1 | 3.01 | 1.32 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | | broken: Unavailable: the machine's worker, or init in the machine, does not answer | | | | | 2.78 | | |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3474 | 0 | 0 |  | 13.2 | r2 | 2.99 | 1.30 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10882 | 0 | 0 |  | 4.4 | r2 | 3.13 | 0.77 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6086 | 0 | 0 |  | 30.3 | r2 | 2.80 | 1.33 | 0.2 |
| control | none | 472 | 0 | 0 |  | 0.0 | r1 | 2.99 | 1.40 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2957 | 0 | 0 |  | 0.0 | r1 | 3.05 | 0.92 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3189 | 0 | 0 |  | 10.3 | r2 | 3.19 | 1.09 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3253 | 482 | 0 | 4.0 to 23.5 | 10.4 | r2 | 3.01 | 1.39 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1759 | 589 | 6545 | -38.3 to 3.0 | 1.1 | r1 | 3.14 | 1.14 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5250 | 0 | 0 |  | 3.8 | r2 | 3.09 | 1.24 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6490 | 0 | 0 |  | 0.0 | r1 | 3.17 | 1.48 | 27.8 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1406 | 0 | 0 |  | 0.0 | r1 | 3.32 | 1.20 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4557 | 2813 | 0 | 3.0 to 17.6 | 0.0 | r2 | 3.31 | 1.31 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 10159 | 3067 | 0 | 3.0 to 19.1 | 0.0 | r3 | 3.10 | 1.28 | 27.9 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 11015 | 4001 | 0 | 3.0 to 23.6 | 0.0 | r2 | 3.09 | 1.32 | 27.9 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 11990 | 5071 | 0 | 3.0 to 29.1 | 0.0 | r3 | 3.06 | 1.30 | 27.8 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 924 | 0 | 0 |  | 2.1 | r1 | 2.91 | 1.14 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3253 | 0 | 0 |  | 6.7 | r2 | 3.30 | 1.25 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 8867 | 0 | 0 |  | 13.2 | r2 | 3.30 | 1.53 | 28.4 |
| crash-primary | 7 crash r1; 45 restart r1 | 11086 | 0 | 0 |  | 4.4 | r2 | 3.15 | 1.59 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6262 | 0 | 0 |  | 29.5 | r2 | 3.14 | 1.48 | 0.1 |
| control | none | 495 | 0 | 0 |  | 0.0 | r1 | 3.09 | 1.63 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2952 | 0 | 0 |  | 0.0 | r1 | 3.53 | 1.89 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3394 | 0 | 0 |  | 10.3 | r2 | 3.37 | 1.40 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 8561 | 0 | 0 |  | 10.8 | r2 | 3.14 | 1.70 | 27.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 7120 | 1431 | 0 | -4.5 to 2.9 | 1.3 | r1 | 3.26 | 1.67 | 28.3 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4695 | 0 | 0 |  | 4.3 | r2 | 3.26 | 1.05 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6435 | 0 | 0 |  | 0.0 | r1 | 3.18 | 1.02 | 27.8 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6678 | 0 | 0 |  | 0.0 | r1 | 2.99 | 1.06 | 27.9 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 9641 | 2826 | 0 | 3.3 to 18.2 | 0.0 | r2 | 3.17 | 1.29 | 27.9 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4987 | 3269 | 0 | 3.0 to 20.0 | 0.1 | r2 | 3.41 | 1.09 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5432 | 3852 | 0 | 3.0 to 23.0 | 0.0 | r3 | 3.21 | 1.13 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6681 | 4956 | 0 | 2.9 to 28.7 | 0.0 | r3 | 3.19 | 1.11 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 913 | 0 | 0 |  | 2.1 | r1 | 3.10 | 1.06 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 2813 | 0 | 0 |  | 6.5 | r2 | 3.03 | 1.30 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3611 | 0 | 0 |  | 12.1 | r2 | 3.00 | 0.98 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10877 | 0 | 0 |  | 4.2 | r2 | 3.48 | 1.36 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5951 | 0 | 0 |  | 30.0 | r2 | 3.29 | 1.29 | 0.2 |
| control | none | 5570 | 0 | 0 |  | 0.0 | r1 | 3.54 | 1.48 | 27.4 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2887 | 0 | 0 |  | 0.1 | r1 | 3.44 | 1.26 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3220 | 0 | 0 |  | 10.4 | r2 | 3.22 | 1.17 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3475 | 0 | 0 |  | 10.5 | r2 | 3.17 | 1.21 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 6938 | 5885 | 2037 | -43.5 to 3.0 | 1.2 | r1 | 3.61 | 2.05 | 27.9 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 10146 | 0 | 0 |  | 4.2 | r2 | 3.63 | 1.98 | 27.9 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6268 | 0 | 0 |  | 0.0 | r1 | 3.45 | 1.86 | 26.9 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6942 | 0 | 0 |  | 0.0 | r1 | 5.77 | 4.76 | 28.8 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 9856 | 2921 | 0 | 3.0 to 18.1 | 0.0 | r2 | 3.62 | 1.99 | 27.9 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 10031 | 3172 | 0 | 3.0 to 19.4 | 0.1 | r3 | 3.70 | 1.69 | 27.8 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 10974 | 3899 | 0 | 3.0 to 23.1 | 0.0 | r2 | 3.52 | 1.67 | 28.0 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 11957 | 4968 | 0 | 3.0 to 28.9 | 0.1 | r2 | 3.98 | 2.09 | 27.9 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 6254 | 0 | 0 |  | 2.1 | r1 | 3.96 | 1.77 | 28.0 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8735 | 0 | 0 |  | 6.8 | r2 | 3.67 | 1.89 | 27.9 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 8557 | 0 | 0 |  | 13.2 | r2 | 3.51 | 1.89 | 27.9 |
| crash-primary | 7 crash r1; 45 restart r1 | 16208 | 0 | 0 |  | 4.1 | r2 | 3.83 | 1.76 | 27.9 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6188 | 0 | 0 |  | 29.7 | r2 | 1.13 | 0.72 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 392 | 0 | 0 |  | 0.0 | r1 | 12.66 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2911 | 0 | 0 |  | 0.0 | r1 | 12.67 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3563 | 512 | 0 | 4.0 to 23.8 | 10.3 | r3 | 12.62 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3405 | 0 | 0 |  | 11.1 | r3 | 12.60 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1769 | 580 | 925 | -4.8 to 3.0 | 1.0 | r1 | 12.66 |  | 0.0 |
