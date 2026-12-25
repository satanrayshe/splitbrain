# redis-sentinel (default), run 1225-195448

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 425 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2929 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3360 | 11.1 (11.1 to 11.1) | r2 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3405 | 11.1 (11.1 to 11.1) | r2 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 608 (604 to 800) | 1797 | 1.1 (1.0 to 1.2) | r1 5 | 0 | r1 3229 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4852 | 4.3 (4.0 to 4.4) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1194 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1385 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2831 (2788 to 2888) | 4543 | 0.0 (0.0 to 0.0) | r2 3, r3 2 | 2052 | r1 14151 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3152 (3100 to 3204) | 4902 | 0.0 (0.0 to 0.0) | r2 3, r3 2 | 1988 | r1 15768 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3893 (3868 to 4012) | 5496 | 0.0 (0.0 to 0.1) | r2 4, r3 1 | 1948 | r1 19554 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4994 (4906 to 5129) | 6832 | 0.0 (0.0 to 0.0) | r2 5 | 2102 | r1 25059 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 944 | 2.0 (2.0 to 2.1) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3313 | 6.1 (6.0 to 6.1) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3453 | 12.1 (12.1 to 12.1) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11073 | 4.2 (3.6 to 4.3) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 6168 | 29.5 (29.4 to 30.0) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 420 | 0 | 0 |  | 0.0 | r1 | 1.66 | 0.60 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 3138 | 0 | 0 |  | 0.0 | r1 | 1.85 | 0.65 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3360 | 0 | 0 |  | 11.1 | r2 | 1.79 | 0.67 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3410 | 0 | 0 |  | 11.1 | r2 | 1.54 | 0.67 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1797 | 604 | 7533 | -42.4 to 3.0 | 1.1 | r1 | 1.75 | 0.70 | 0.0 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4871 | 0 | 0 |  | 4.3 | r2 | 1.64 | 0.76 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1188 | 0 | 0 |  | 0.0 | r1 | 1.74 | 0.80 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1385 | 0 | 0 |  | 0.0 | r1 | 2.00 | 0.80 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4556 | 2888 | 0 | 3.0 to 17.8 | 0.0 | r2 | 1.71 | 0.61 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4733 | 3152 | 0 | 3.0 to 19.2 | 0.0 | r3 | 1.65 | 0.71 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5506 | 3901 | 0 | 3.0 to 23.1 | 0.0 | r2 | 1.81 | 0.82 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6861 | 5129 | 0 | 3.0 to 29.5 | 0.0 | r2 | 1.75 | 0.64 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 1138 | 0 | 0 |  | 2.0 | r1 | 1.72 | 0.63 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3318 | 0 | 0 |  | 6.0 | r2 | 1.71 | 0.71 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3445 | 0 | 0 |  | 12.1 | r2 | 1.70 | 0.64 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11073 | 0 | 0 |  | 4.2 | r2 | 1.69 | 0.68 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5888 | 0 | 0 |  | 30.0 | r2 | 1.79 | 0.73 | 0.1 |
| control | none | 424 | 0 | 0 |  | 0.0 | r1 | 1.87 | 0.77 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2929 | 0 | 0 |  | 0.0 | r1 | 1.66 | 0.70 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3173 | 0 | 0 |  | 11.1 | r2 | 1.58 | 0.74 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3405 | 0 | 0 |  | 11.1 | r2 | 1.57 | 0.55 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1784 | 612 | 739 | -6.1 to 3.0 | 1.0 | r1 | 1.83 | 0.76 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4852 | 0 | 0 |  | 4.4 | r2 | 1.59 | 0.63 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1195 | 0 | 0 |  | 0.0 | r1 | 1.70 | 0.68 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1380 | 0 | 0 |  | 0.0 | r1 | 2.10 | 0.81 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4543 | 2812 | 0 | 3.0 to 17.6 | 0.0 | r2 | 1.57 | 0.97 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4917 | 3160 | 0 | 3.0 to 19.4 | 0.0 | r2 | 1.85 | 0.73 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5277 | 3868 | 0 | 3.0 to 23.0 | 0.1 | r2 | 1.97 | 0.76 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6656 | 5060 | 0 | 3.0 to 29.1 | 0.0 | r2 | 1.77 | 0.91 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 944 | 0 | 0 |  | 2.0 | r1 | 1.79 | 0.84 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3123 | 0 | 0 |  | 6.1 | r2 | 1.72 | 0.92 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3448 | 0 | 0 |  | 12.1 | r2 | 1.86 | 0.82 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11092 | 0 | 0 |  | 4.3 | r2 | 1.61 | 0.58 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6213 | 0 | 0 |  | 29.4 | r2 | 1.59 | 0.66 | 0.1 |
| control | none | 629 | 0 | 0 |  | 0.0 | r1 | 1.67 | 0.74 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 3141 | 0 | 0 |  | 0.0 | r1 | 1.74 | 0.55 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3365 | 0 | 0 |  | 11.1 | r2 | 1.67 | 0.66 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3622 | 0 | 0 |  | 11.1 | r2 | 1.71 | 0.62 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1785 | 605 | 10169 | -55.0 to 3.0 | 1.2 | r1 | 1.81 | 0.64 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5077 | 0 | 0 |  | 4.3 | r2 | 1.79 | 0.66 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1197 | 0 | 0 |  | 0.0 | r1 | 1.67 | 0.68 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1388 | 0 | 0 |  | 0.0 | r1 | 1.81 | 0.78 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4516 | 2831 | 0 | 3.0 to 17.7 | 0.0 | r3 | 1.78 | 0.63 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4902 | 3152 | 0 | 3.0 to 19.3 | 0.0 | r3 | 1.61 | 0.80 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5496 | 3893 | 0 | 2.9 to 23.1 | 0.0 | r3 | 1.65 | 0.86 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6853 | 4906 | 0 | 3.0 to 28.4 | 0.0 | r2 | 2.03 | 0.87 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 1137 | 0 | 0 |  | 2.0 | r1 | 1.89 | 0.89 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3313 | 0 | 0 |  | 6.1 | r2 | 1.93 | 0.85 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3453 | 0 | 0 |  | 12.1 | r2 | 1.70 | 0.69 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11172 | 0 | 0 |  | 3.7 | r2 | 1.74 | 0.66 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6178 | 0 | 0 |  | 29.5 | r2 | 1.89 | 0.69 | 0.1 |
| control | none | 430 | 0 | 0 |  | 0.0 | r1 | 1.76 | 0.66 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2915 | 0 | 0 |  | 0.0 | r1 | 2.04 | 0.82 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3155 | 0 | 0 |  | 11.1 | r2 | 2.08 | 0.87 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3395 | 0 | 0 |  | 11.1 | r2 | 1.83 | 0.80 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 2160 | 800 | 7808 | -43.8 to 3.0 | 1.1 | r1 | 1.96 | 0.94 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4684 | 0 | 0 |  | 4.0 | r2 | 1.99 | 0.94 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1183 | 0 | 0 |  | 0.0 | r1 | 1.93 | 1.07 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1385 | 0 | 0 |  | 0.0 | r1 | 2.02 | 0.99 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4487 | 2832 | 0 | 3.0 to 17.8 | 0.0 | r2 | 1.99 | 0.94 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4884 | 3100 | 0 | 3.0 to 19.1 | 0.0 | r2 | 1.78 | 0.68 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5457 | 3880 | 0 | 3.0 to 23.1 | 0.0 | r2 | 1.81 | 0.62 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6832 | 4994 | 0 | 3.0 to 28.9 | 0.0 | r2 | 1.64 | 0.75 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 941 | 0 | 0 |  | 2.1 | r1 | 1.83 | 0.67 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3514 | 0 | 0 |  | 6.1 | r2 | 1.86 | 0.67 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3865 | 0 | 0 |  | 12.1 | r2 | 1.90 | 0.67 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10978 | 0 | 0 |  | 3.6 | r2 | 1.79 | 0.81 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6168 | 0 | 0 |  | 29.5 | r2 | 1.79 | 0.71 | 0.1 |
| control | none | 425 | 0 | 0 |  | 0.0 | r1 | 1.90 | 0.93 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2896 | 0 | 0 |  | 0.0 | r1 | 1.87 | 0.82 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3552 | 0 | 0 |  | 11.1 | r2 | 1.95 | 0.85 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3362 | 0 | 0 |  | 11.1 | r2 | 2.04 | 0.83 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1808 | 608 | 1297 | -9.3 to 3.0 | 1.1 | r1 | 1.84 | 0.74 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4838 | 0 | 0 |  | 4.3 | r2 | 1.85 | 0.73 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1194 | 0 | 0 |  | 0.0 | r1 | 1.72 | 0.74 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1387 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.64 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4695 | 2788 | 0 | 3.0 to 17.6 | 0.0 | r3 | 2.03 | 0.76 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4915 | 3204 | 0 | 3.0 to 19.7 | 0.0 | r2 | 1.85 | 0.79 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5761 | 4012 | 0 | 3.0 to 23.9 | 0.0 | r2 | 1.81 | 0.80 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6530 | 4970 | 0 | 3.0 to 29.0 | 0.0 | r2 | 1.95 | 0.77 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 939 | 0 | 0 |  | 2.0 | r1 | 2.24 | 0.90 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3122 | 0 | 0 |  | 6.1 | r2 | 1.82 | 0.73 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3467 | 0 | 0 |  | 12.1 | r2 | 1.93 | 0.72 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10947 | 0 | 0 |  | 4.3 | r2 | 2.00 | 0.73 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6108 | 0 | 0 |  | 29.4 | r2 | 0.71 | 0.55 | 0.0 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 387 | 0 | 0 |  | 0.0 | r1 | 12.08 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2872 | 0 | 0 |  | 0.0 | r1 | 12.11 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3046 | 0 | 0 |  | 11.6 | r3 | 12.08 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3160 | 502 | 0 | 4.0 to 24.0 | 10.5 | r3 | 12.03 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1732 | 568 | 916 | -4.8 to 3.0 | 1.0 | r1 | 12.01 |  | 0.0 |
