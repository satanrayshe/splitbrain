# redis-sentinel (default), run 1225-165215

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 447 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2925 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3356 | 11.2 (11.2 to 11.2) | r2 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3244 | 11.2 (11.2 to 11.2) | r2 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 605 (582 to 611) | 1783 | 1.1 (1.1 to 1.2) | r1 5 | 0 | r1 2992 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4865 | 4.3 (3.9 to 4.4) | r2 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1184 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1392 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2819 (2783 to 2890) | 4541 | 0.1 (0.0 to 0.1) | r2 2, r3 3 | 2041 | r1 14174 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3101 (3078 to 3169) | 4729 | 0.1 (0.0 to 0.1) | r2 2, r3 3 | 1937 | r1 15592 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3867 (3841 to 3876) | 5504 | 0.1 (0.0 to 0.1) | r2 4, r3 1 | 1931 | r1 19320 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 4896 (4791 to 4970) | 6533 | 0.1 (0.0 to 0.1) | r2 1, r3 4 | 1991 | r1 24463 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 949 | 2.1 (2.0 to 2.2) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3404 | 6.2 (6.2 to 6.2) | r2 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3205 | 12.6 (12.1 to 12.7) | r2 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10999 | 4.3 (4.0 to 4.4) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5932 | 30.0 (29.8 to 30.4) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 469 | 0 | 0 |  | 0.0 | r1 | 2.17 | 0.97 | 0.4 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2932 | 0 | 0 |  | 0.0 | r1 | 2.64 | 1.20 | 0.3 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3165 | 0 | 0 |  | 11.2 | r2 | 2.49 | 0.77 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3232 | 0 | 0 |  | 11.2 | r2 | 2.34 | 0.84 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1604 | 611 | 7482 | -43.7 to 3.0 | 1.1 | r1 | 2.37 | 0.98 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4865 | 0 | 0 |  | 4.4 | r2 | 2.11 | 0.69 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1223 | 0 | 0 |  | 0.0 | r1 | 2.13 | 0.76 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1378 | 0 | 0 |  | 0.0 | r1 | 2.12 | 0.82 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4558 | 2890 | 0 | 3.0 to 18.0 | 0.1 | r2 | 2.22 | 1.10 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4729 | 3101 | 0 | 3.0 to 19.1 | 0.1 | r3 | 2.57 | 1.05 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5504 | 3876 | 0 | 3.0 to 23.1 | 0.1 | r2 | 2.29 | 1.09 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6505 | 4970 | 0 | 3.0 to 28.9 | 0.1 | r3 | 2.31 | 0.90 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 941 | 0 | 0 |  | 2.0 | r1 | 2.81 | 0.74 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3249 | 0 | 0 |  | 6.2 | r2 | 2.63 | 0.75 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 2950 | 0 | 0 |  | 12.1 | r2 | 2.72 | 1.08 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 11070 | 0 | 0 |  | 4.2 | r2 | 2.46 | 0.77 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6095 | 0 | 0 |  | 30.0 | r2 | 2.64 | 1.01 | 0.2 |
| control | none | 454 | 0 | 0 |  | 0.0 | r1 | 2.75 | 1.21 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2936 | 0 | 0 |  | 0.0 | r1 | 3.00 | 1.15 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3194 | 0 | 0 |  | 11.2 | r2 | 2.95 | 1.02 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3239 | 0 | 0 |  | 11.2 | r2 | 2.96 | 1.22 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1612 | 584 | 2290 | -15.7 to 2.9 | 1.1 | r1 | 2.66 | 1.22 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4680 | 0 | 0 |  | 4.3 | r2 | 2.59 | 1.22 | 0.4 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1184 | 0 | 0 |  | 0.0 | r1 | 2.58 | 1.21 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1392 | 0 | 0 |  | 0.0 | r1 | 2.81 | 1.32 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4541 | 2877 | 0 | 3.0 to 18.0 | 0.0 | r2 | 2.72 | 1.21 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4719 | 3078 | 0 | 3.0 to 19.0 | 0.0 | r2 | 2.81 | 1.17 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5465 | 3862 | 0 | 2.9 to 23.0 | 0.0 | r2 | 2.58 | 1.19 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6533 | 4921 | 0 | 3.0 to 28.5 | 0.0 | r3 | 3.00 | 1.07 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 949 | 0 | 0 |  | 2.0 | r1 | 2.38 | 1.06 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3449 | 0 | 0 |  | 6.2 | r2 | 2.70 | 1.15 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3253 | 0 | 0 |  | 12.7 | r2 | 2.71 | 1.00 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10852 | 0 | 0 |  | 4.3 | r2 | 2.54 | 1.06 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5917 | 0 | 0 |  | 29.9 | r2 | 2.76 | 1.01 | 0.3 |
| control | none | 447 | 0 | 0 |  | 0.0 | r1 | 2.47 | 0.83 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2925 | 0 | 0 |  | 0.0 | r1 | 2.70 | 0.81 | 0.3 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3374 | 0 | 0 |  | 11.2 | r2 | 2.64 | 1.03 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3244 | 0 | 0 |  | 11.2 | r2 | 2.81 | 0.85 | 0.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1794 | 605 | 1755 | -13.6 to 2.8 | 1.1 | r1 | 2.68 | 0.94 | 0.5 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4685 | 0 | 0 |  | 4.3 | r2 | 2.34 | 0.77 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1176 | 0 | 0 |  | 0.0 | r1 | 2.65 | 1.21 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1390 | 0 | 0 |  | 0.0 | r1 | 2.50 | 0.80 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4533 | 2805 | 0 | 2.9 to 17.6 | 0.1 | r3 | 2.61 | 0.69 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4707 | 3087 | 0 | 2.9 to 19.1 | 0.0 | r3 | 2.55 | 0.71 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5357 | 3841 | 0 | 2.9 to 23.0 | 0.1 | r2 | 3.11 | 1.30 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6445 | 4896 | 0 | 2.9 to 28.5 | 0.1 | r2 | 2.94 | 0.95 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 956 | 0 | 0 |  | 2.1 | r1 | 3.02 | 0.99 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3411 | 0 | 0 |  | 6.2 | r2 | 2.70 | 1.06 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3166 | 0 | 0 |  | 12.1 | r2 | 2.42 | 0.79 | 0.7 |
| crash-primary | 7 crash r1; 45 restart r1 | 10947 | 0 | 0 |  | 4.0 | r2 | 2.41 | 0.86 | 0.5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5855 | 0 | 0 |  | 30.3 | r2 | 2.49 | 0.97 | 0.3 |
| control | none | 433 | 0 | 0 |  | 0.0 | r1 | 2.55 | 0.70 | 0.3 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2900 | 0 | 0 |  | 0.0 | r1 | 2.87 | 0.92 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3356 | 0 | 0 |  | 11.2 | r2 | 2.77 | 0.84 | 0.3 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3552 | 0 | 0 |  | 11.2 | r2 | 2.71 | 1.03 | 0.3 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1984 | 610 | 828 | -8.4 to 3.0 | 1.1 | r1 | 2.73 | 0.85 | 0.3 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4867 | 0 | 0 |  | 4.4 | r2 | 2.62 | 0.93 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1189 | 0 | 0 |  | 0.0 | r1 | 2.78 | 0.93 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1404 | 0 | 0 |  | 0.0 | r1 | 2.79 | 0.84 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4557 | 2819 | 0 | 3.0 to 17.8 | 0.1 | r3 | 2.52 | 0.85 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4920 | 3169 | 0 | 2.9 to 19.4 | 0.1 | r2 | 2.54 | 0.83 | 0.3 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5688 | 3874 | 0 | 3.0 to 23.1 | 0.1 | r3 | 2.60 | 1.00 | 0.4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6677 | 4885 | 0 | 3.0 to 28.4 | 0.0 | r3 | 2.57 | 0.99 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 957 | 0 | 0 |  | 2.1 | r1 | 2.66 | 0.99 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3393 | 0 | 0 |  | 6.2 | r2 | 3.08 | 1.01 | 0.3 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3205 | 0 | 0 |  | 12.6 | r2 | 3.44 | 1.05 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 11035 | 0 | 0 |  | 4.3 | r2 | 3.02 | 0.98 | 0.5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5983 | 0 | 0 |  | 30.4 | r2 | 3.07 | 0.99 | 0.3 |
| control | none | 404 | 0 | 0 |  | 0.0 | r1 | 2.89 | 1.20 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2834 | 0 | 0 |  | 0.1 | r1 | 2.44 | 0.95 | 0.3 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3454 | 0 | 0 |  | 11.2 | r2 | 2.70 | 0.89 | 0.4 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3269 | 0 | 0 |  | 11.2 | r2 | 2.51 | 1.28 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1783 | 582 | 8639 | -51.5 to 2.9 | 1.2 | r1 | 2.70 | 0.83 | 0.4 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4871 | 0 | 0 |  | 3.9 | r2 | 2.67 | 0.79 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1143 | 0 | 0 |  | 0.0 | r1 | 2.67 | 0.90 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1536 | 0 | 0 |  | 0.0 | r1 | 2.59 | 1.13 | 0.5 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4499 | 2783 | 0 | 2.9 to 17.4 | 0.1 | r3 | 2.92 | 0.86 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4873 | 3157 | 0 | 3.0 to 19.4 | 0.1 | r3 | 3.16 | 0.69 | 0.4 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5573 | 3867 | 0 | 2.9 to 23.0 | 0.0 | r2 | 2.74 | 1.13 | 0.4 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6610 | 4791 | 0 | 2.9 to 28.0 | 0.1 | r3 | 2.39 | 0.76 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 812 | 0 | 0 |  | 2.2 | r1 | 3.10 | 0.91 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3404 | 0 | 0 |  | 6.2 | r2 | 2.55 | 0.97 | 0.4 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3206 | 0 | 0 |  | 12.7 | r2 | 2.91 | 0.80 | 0.4 |
| crash-primary | 7 crash r1; 45 restart r1 | 10999 | 0 | 0 |  | 4.4 | r2 | 2.82 | 1.01 | 0.4 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5932 | 0 | 0 |  | 29.8 | r2 | 0.83 | 0.44 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 384 | 0 | 0 |  | 0.0 | r1 | 12.64 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2904 | 0 | 0 |  | 0.0 | r1 | 12.63 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3332 | 0 | 0 |  | 11.2 | r3 | 12.63 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3281 | 498 | 0 | 4.0 to 23.9 | 10.6 | r2 | 12.58 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1752 | 572 | 912 | -4.8 to 3.0 | 1.0 | r1 | 12.68 |  | 0.0 |
