# redis-sentinel (default), run 1225-155448

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after |
|---|---|---:|---:|---:|---:|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 424 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2956 | 0.0 (0.0 to 0.1) | r1 5 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 1 of 5 | 0 (0 to 510) | 3232 | 10.6 (10.5 to 10.6) | r3 5 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 1 of 5 | 0 (0 to 504) | 3489 | 10.6 (10.6 to 10.6) | r3 5 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 611 (604 to 615) | 1612 | 1.1 (1.0 to 1.1) | r1 5 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4770 | 4.1 (4.0 to 4.4) | r3 5 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1192 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1400 | 0.0 (0.0 to 0.1) | r1 5 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 2868 (2812 to 2916) | 4490 | 0.0 (0.0 to 0.0) | r3 5 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 3088 (3072 to 3132) | 4717 | 0.0 (0.0 to 0.1) | r3 5 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 3912 (3848 to 3933) | 5462 | 0.1 (0.0 to 0.1) | r3 5 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 5072 (5000 to 5105) | 12153 | 0.1 (0.0 to 0.1) | r3 5 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 917 | 2.1 (2.1 to 2.2) | r1 5 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3515 | 6.6 (6.6 to 6.6) | r3 5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3686 | 12.2 (12.1 to 12.2) | r3 5 |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 10888 | 4.3 (4.3 to 4.3) | r3 5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 6042 | 30.2 (29.9 to 30.3) | r3 5 |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 424 | 0 | 0 |  | 0.0 | r1 | 1.44 | 0.76 | 0.1 |
| control | none | 410 | 0 | 0 |  | 0.0 | r1 | 1.33 | 0.75 | 0.1 |
| control | none | 424 | 0 | 0 |  | 0.0 | r1 | 1.57 | 1.02 | 0.1 |
| control | none | 410 | 0 | 0 |  | 0.0 | r1 | 1.66 | 0.99 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 1.65 | 0.45 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2956 | 0 | 0 |  | 0.0 | r1 | 1.84 | 0.44 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2941 | 0 | 0 |  | 0.0 | r1 | 1.65 | 0.40 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2945 | 0 | 0 |  | 0.0 | r1 | 1.81 | 1.02 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2964 | 0 | 0 |  | 0.1 | r1 | 1.60 | 0.71 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2964 | 0 | 0 |  | 0.1 | r1 | 1.60 | 0.91 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3246 | 0 | 0 |  | 10.6 | r3 | 1.51 | 0.68 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3226 | 0 | 0 |  | 10.5 | r3 | 1.51 | 0.67 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3219 | 510 | 0 | 4.0 to 24.0 | 10.6 | r3 | 2.03 | 0.93 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3232 | 0 | 0 |  | 10.6 | r3 | 1.87 | 0.96 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3401 | 0 | 0 |  | 10.6 | r3 | 1.95 | 0.93 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3496 | 504 | 0 | 4.0 to 23.8 | 10.6 | r3 | 1.74 | 0.96 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3501 | 0 | 0 |  | 10.6 | r3 | 1.77 | 1.09 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3238 | 0 | 0 |  | 10.6 | r3 | 1.62 | 1.07 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3489 | 0 | 0 |  | 10.6 | r3 | 1.86 | 1.03 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3251 | 0 | 0 |  | 10.6 | r3 | 1.79 | 1.11 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1612 | 611 | 3437 | -19.6 to 2.9 | 1.1 | r1 | 1.62 | 0.71 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1806 | 614 | 3402 | -19.7 to 3.0 | 1.0 | r1 | 1.75 | 0.74 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1606 | 606 | 3365 | -19.7 to 2.9 | 1.1 | r1 | 1.73 | 0.73 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1807 | 615 | 3417 | -19.6 to 3.0 | 1.1 | r1 | 1.67 | 0.60 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1600 | 604 | 6074 | -34.5 to 2.9 | 1.1 | r1 | 1.75 | 0.84 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4770 | 0 | 0 |  | 4.0 | r3 | 1.63 | 0.85 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4755 | 0 | 0 |  | 4.1 | r3 | 1.78 | 0.87 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4726 | 0 | 0 |  | 4.0 | r3 | 1.65 | 0.85 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4837 | 0 | 0 |  | 4.4 | r3 | 1.77 | 0.78 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 10579 | 0 | 0 |  | 4.3 | r3 | 1.71 | 0.65 | 29.9 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1192 | 0 | 0 |  | 0.0 | r1 | 1.79 | 0.77 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1202 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.59 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1190 | 0 | 0 |  | 0.0 | r1 | 1.70 | 0.67 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1192 | 0 | 0 |  | 0.0 | r1 | 1.69 | 0.70 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1204 | 0 | 0 |  | 0.0 | r1 | 1.72 | 0.72 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1409 | 0 | 0 |  | 0.0 | r1 | 1.77 | 0.64 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1400 | 0 | 0 |  | 0.1 | r1 | 1.76 | 0.66 | 0.3 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1391 | 0 | 0 |  | 0.0 | r1 | 1.81 | 0.71 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1410 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.70 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1379 | 0 | 0 |  | 0.0 | r1 | 1.64 | 0.94 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4472 | 2868 | 0 | 3.0 to 18.0 | 0.0 | r3 | 2.03 | 0.71 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4490 | 2844 | 0 | 3.0 to 17.9 | 0.0 | r3 | 1.86 | 0.58 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4497 | 2812 | 0 | 2.9 to 17.7 | 0.0 | r3 | 1.90 | 1.00 | 0.3 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4477 | 2916 | 0 | 3.0 to 18.3 | 0.0 | r3 | 1.93 | 0.68 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 4498 | 2896 | 0 | 3.0 to 18.1 | 0.0 | r3 | 1.95 | 0.74 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4699 | 3086 | 0 | 3.0 to 19.1 | 0.0 | r3 | 2.16 | 0.74 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4920 | 3072 | 0 | 3.0 to 19.0 | 0.0 | r3 | 1.98 | 0.64 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4707 | 3132 | 0 | 3.0 to 19.4 | 0.0 | r3 | 2.07 | 0.94 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4912 | 3121 | 0 | 2.9 to 19.1 | 0.1 | r3 | 1.80 | 1.12 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 4717 | 3088 | 0 | 3.0 to 19.0 | 0.1 | r3 | 1.75 | 1.08 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5499 | 3924 | 0 | 3.0 to 23.3 | 0.1 | r3 | 1.84 | 1.11 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5529 | 3912 | 0 | 3.0 to 23.2 | 0.0 | r3 | 1.74 | 1.12 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5462 | 3864 | 0 | 3.0 to 23.1 | 0.1 | r3 | 1.89 | 0.78 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5429 | 3933 | 0 | 3.0 to 23.4 | 0.1 | r3 | 1.97 | 0.93 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5248 | 3848 | 0 | 3.0 to 23.0 | 0.1 | r3 | 1.89 | 0.85 | 0.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 6672 | 5072 | 0 | 3.0 to 29.4 | 0.1 | r3 | 1.84 | 0.94 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 12379 | 5000 | 0 | 3.0 to 28.8 | 0.0 | r3 | 1.93 | 0.52 | 29.9 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 12153 | 5105 | 0 | 3.0 to 29.3 | 0.1 | r3 | 1.98 | 0.75 | 28.8 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 12419 | 5096 | 0 | 3.0 to 29.4 | 0.1 | r3 | 1.97 | 0.76 | 29.9 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 12144 | 5056 | 0 | 3.0 to 29.1 | 0.0 | r3 | 1.94 | 0.57 | 28.7 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 925 | 0 | 0 |  | 2.2 | r1 | 1.90 | 0.73 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 910 | 0 | 0 |  | 2.2 | r1 | 1.74 | 0.74 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 914 | 0 | 0 |  | 2.1 | r1 | 1.80 | 0.74 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 922 | 0 | 0 |  | 2.1 | r1 | 2.01 | 0.73 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 917 | 0 | 0 |  | 2.1 | r1 | 1.77 | 0.69 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3336 | 0 | 0 |  | 6.6 | r3 | 1.76 | 0.84 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3335 | 0 | 0 |  | 6.6 | r3 | 1.79 | 0.68 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3577 | 0 | 0 |  | 6.6 | r3 | 1.82 | 0.74 | 0.3 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 9035 | 0 | 0 |  | 6.6 | r3 | 2.01 | 1.46 | 29.7 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3515 | 0 | 0 |  | 6.6 | r3 | 1.17 | 0.71 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3489 | 0 | 0 |  | 12.1 | r3 | 1.98 | 1.06 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3479 | 0 | 0 |  | 12.1 | r3 | 1.96 | 1.15 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3712 | 0 | 0 |  | 12.2 | r3 | 1.91 | 1.00 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3693 | 0 | 0 |  | 12.2 | r3 | 1.92 | 0.94 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3686 | 0 | 0 |  | 12.2 | r3 | 2.04 | 1.06 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10861 | 0 | 0 |  | 4.3 | r3 | 1.93 | 0.94 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10893 | 0 | 0 |  | 4.3 | r3 | 1.78 | 0.67 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10874 | 0 | 0 |  | 4.3 | r3 | 2.03 | 0.96 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10903 | 0 | 0 |  | 4.3 | r3 | 1.79 | 0.60 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 10888 | 0 | 0 |  | 4.3 | r3 | 2.00 | 0.93 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6031 | 0 | 0 |  | 30.3 | r3 | 2.17 | 0.86 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6042 | 0 | 0 |  | 30.3 | r3 | 2.10 | 0.96 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6078 | 0 | 0 |  | 30.2 | r3 | 2.02 | 0.87 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6075 | 0 | 0 |  | 30.2 | r3 | 1.94 | 1.10 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5939 | 0 | 0 |  | 29.9 | r3 | 0.67 | 0.52 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 396 | 0 | 0 |  | 0.0 | r1 | 11.74 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2938 | 0 | 0 |  | 0.0 | r1 | 11.73 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3316 | 1025 | 0 | 4.0 to 23.9 | 10.1 | r3 | 11.72 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3333 | 0 | 0 |  | 10.8 | r3 | 11.74 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 1776 | 584 | 944 | -4.8 to 3.0 | 1.0 | r1 | 11.73 |  | 0.0 |
