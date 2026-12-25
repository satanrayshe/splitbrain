# redis-sentinel (guarded), run 1225-192546

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 451 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2917 | 0.0 (0.0 to 0.1) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 3358 | 10.6 (10.4 to 10.7) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3458 | 10.6 (10.6 to 11.1) | r3 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 622 (607 to 5888) | 646 | 6.3 (6.2 to 6.6) | r1 5 | 0 | r1 12706 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4740 | 4.3 (4.1 to 4.4) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 4 (1 broken) | 0 of 4 | 0 (0 to 0) | 1204 | 0.0 (0.0 to 0.0) | r1 4 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 6279 | 0.0 (0.0 to 1.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 596 (349 to 701) | 2291 | 11.8 (10.1 to 13.0) | r3 5 | 0 | r1 2811 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 572 (456 to 640) | 2277 | 13.6 (13.1 to 13.9) | r3 5 | 0 | r1 2802 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 492 (325 to 653) | 2076 | 17.8 (16.9 to 18.7) | r3 5 | 0 | r1 2423 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 416 (394 to 569) | 2197 | 23.2 (22.9 to 24.1) | r3 5 | 0 | r1 2267 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 951 | 2.1 (2.1 to 2.3) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 8227 | 6.1 (6.1 to 6.1) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3428 | 12.1 (12.1 to 12.1) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11102 | 4.3 (3.8 to 4.4) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5879 | 31.0 (30.1 to 32.2) | r3 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 444 | 0 | 0 |  | 0.0 | r1 | 3.07 | 1.08 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2915 | 0 | 0 |  | 0.0 | r1 | 2.79 | 0.90 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3566 | 0 | 0 |  | 10.6 | r3 | 2.67 | 1.11 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3431 | 0 | 0 |  | 10.6 | r3 | 2.65 | 1.34 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 632 | 622 | 7808 | -46.8 to 3.0 | 6.2 | r1 | 2.60 | 0.97 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4604 | 0 | 0 |  | 4.4 | r3 | 2.78 | 1.42 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1197 | 0 | 0 |  | 0.0 | r1 | 2.68 | 1.17 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1391 | 0 | 0 |  | 0.0 | r1 | 2.75 | 1.27 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2053 | 349 | 0 | 3.0 to 4.8 | 13.0 | r3 | 2.68 | 1.11 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2325 | 580 | 0 | 3.0 to 6.0 | 13.6 | r3 | 2.72 | 1.15 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2076 | 492 | 0 | 3.0 to 5.5 | 17.8 | r3 | 2.70 | 1.10 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2189 | 416 | 0 | 3.0 to 5.2 | 23.6 | r3 | 2.80 | 1.07 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 953 | 0 | 0 |  | 2.1 | r1 | 2.44 | 1.50 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3202 | 0 | 0 |  | 6.1 | r3 | 2.96 | 1.37 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3617 | 0 | 0 |  | 12.1 | r3 | 3.18 | 1.50 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11041 | 0 | 0 |  | 4.3 | r3 | 3.09 | 1.53 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 6072 | 0 | 0 |  | 30.1 | r3 | 2.74 | 0.89 | 0.1 |
| control | none | 451 | 0 | 0 |  | 0.0 | r1 | 2.93 | 1.30 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2928 | 0 | 0 |  | 0.0 | r1 | 3.18 | 1.38 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3358 | 0 | 0 |  | 10.6 | r3 | 2.92 | 0.95 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3632 | 0 | 0 |  | 10.6 | r3 | 3.12 | 1.16 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 646 | 610 | 3106 | -20.6 to 3.0 | 6.2 | r1 | 3.15 | 1.27 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4740 | 0 | 0 |  | 4.3 | r3 | 2.89 | 1.44 | 0.2 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1198 | 0 | 0 |  | 0.0 | r1 | 2.88 | 1.34 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6746 | 0 | 0 |  | 0.0 | r1 | 3.17 | 1.22 | 28.9 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2291 | 596 | 0 | 3.0 to 6.1 | 11.7 | r3 | 3.34 | 1.17 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2172 | 572 | 0 | 3.0 to 6.0 | 13.3 | r3 | 2.99 | 1.37 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2075 | 596 | 0 | 3.0 to 6.1 | 17.8 | r3 | 3.34 | 1.26 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2197 | 404 | 0 | 3.0 to 5.1 | 23.2 | r3 | 3.18 | 1.10 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 952 | 0 | 0 |  | 2.1 | r1 | 3.07 | 1.11 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8393 | 0 | 0 |  | 6.1 | r3 | 3.18 | 1.40 | 28.0 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3396 | 0 | 0 |  | 12.1 | r3 | 3.14 | 1.00 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 15956 | 0 | 0 |  | 4.3 | r3 | 3.29 | 1.55 | 28.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 10837 | 0 | 0 |  | 31.4 | r3 | 3.15 | 1.56 | 28.0 |
| control | none | 5682 | 0 | 0 |  | 0.0 | r1 | 3.47 | 1.37 | 28.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 8163 | 0 | 0 |  | 0.0 | r1 | 3.45 | 1.62 | 27.9 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3341 | 0 | 0 |  | 10.4 | r3 | 3.43 | 1.28 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3458 | 0 | 0 |  | 10.6 | r3 | 3.13 | 1.24 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 611 | 607 | 2051 | -15.7 to 2.8 | 6.3 | r1 | 3.08 | 1.32 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4738 | 0 | 0 |  | 4.3 | r3 | 3.08 | 1.39 | 0.3 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1211 | 0 | 0 |  | 0.0 | r1 | 3.20 | 1.51 | 0.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1418 | 0 | 0 |  | 0.0 | r1 | 3.15 | 1.01 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2380 | 598 | 0 | 2.8 to 5.9 | 11.8 | r3 | 2.94 | 1.04 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2277 | 640 | 0 | 3.0 to 6.3 | 13.1 | r3 | 3.25 | 1.10 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2246 | 653 | 0 | 2.9 to 6.3 | 16.9 | r3 | 3.07 | 1.38 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2045 | 394 | 0 | 3.0 to 5.0 | 23.2 | r3 | 3.10 | 1.31 | 0.2 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 951 | 0 | 0 |  | 2.1 | r1 | 3.15 | 1.47 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3198 | 0 | 0 |  | 6.1 | r3 | 3.22 | 1.39 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3428 | 0 | 0 |  | 12.1 | r3 | 3.12 | 1.42 | 0.2 |
| crash-primary | 7 crash r1; 45 restart r1 | 11102 | 0 | 0 |  | 4.3 | r3 | 3.19 | 1.17 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5728 | 0 | 0 |  | 31.0 | r3 | 3.31 | 1.22 | 0.1 |
| control | none | 5912 | 0 | 0 |  | 0.0 | r1 | 3.18 | 1.33 | 28.8 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2917 | 0 | 0 |  | 0.1 | r1 | 3.03 | 1.19 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2815 | 0 | 0 |  | 10.5 | r3 | 3.19 | 1.03 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2797 | 0 | 0 |  | 11.1 | r3 | 3.02 | 1.40 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 6048 | 5888 | 2400 | -44.7 to 3.0 | 6.6 | r1 | 3.44 | 1.42 | 28.0 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4820 | 0 | 0 |  | 4.3 | r3 | 3.42 | 1.25 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | | broken: RuntimeError: its machines ran unstitched for 3.631 s, and the sentinels call a peer down after 3 s: what they did before the fault cannot be told from the fault | | | | | 4.71 | | |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6279 | 0 | 0 |  | 1.0 | r1 | 3.74 | 1.06 | 26.7 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 7664 | 701 | 0 | 3.0 to 7.7 | 10.1 | r3 | 4.05 | 1.00 | 26.8 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 7559 | 554 | 0 | 3.3 to 6.3 | 13.7 | r3 | 3.77 | 1.31 | 27.5 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 1930 | 357 | 0 | 2.6 to 4.5 | 18.3 | r3 | 3.26 | 1.12 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2283 | 569 | 0 | 3.0 to 5.9 | 22.9 | r3 | 3.96 | 1.12 | 0.3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 830 | 0 | 0 |  | 2.2 | r1 | 4.06 | 1.29 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8227 | 0 | 0 |  | 6.1 | r3 | 3.86 | 1.45 | 26.9 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3407 | 0 | 0 |  | 12.1 | r3 | 3.28 | 1.08 | 0.3 |
| crash-primary | 7 crash r1; 45 restart r1 | 10975 | 0 | 0 |  | 4.4 | r3 | 3.50 | 1.07 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5624 | 0 | 0 |  | 32.2 | r3 | 3.92 | 1.11 | 0.3 |
| control | none | 450 | 0 | 0 |  | 0.0 | r1 | 3.85 | 1.04 | 0.2 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2892 | 0 | 0 |  | 0.0 | r1 | 3.24 | 1.11 | 0.3 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3583 | 0 | 0 |  | 10.7 | r3 | 3.51 | 1.11 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3576 | 0 | 0 |  | 10.6 | r3 | 3.37 | 1.05 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 6049 | 4979 | 0 | -23.1 to 3.0 | 6.4 | r1 | 3.47 | 1.36 | 28.0 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 10129 | 0 | 0 |  | 4.1 | r3 | 3.14 | 1.69 | 28.0 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 6485 | 0 | 0 |  | 0.0 | r1 | 3.46 | 1.63 | 28.2 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 6679 | 0 | 0 |  | 0.0 | r1 | 3.25 | 1.59 | 28.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2211 | 567 | 0 | 2.9 to 5.9 | 12.0 | r3 | 3.42 | 1.73 | 0.3 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2027 | 456 | 0 | 3.0 to 5.3 | 13.9 | r3 | 3.06 | 1.08 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 7152 | 325 | 0 | 3.0 to 4.7 | 18.7 | r3 | 3.50 | 1.39 | 28.3 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 7374 | 484 | 0 | 3.0 to 5.5 | 24.1 | r3 | 3.21 | 1.23 | 28.6 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 816 | 0 | 0 |  | 2.3 | r1 | 3.18 | 1.22 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 8760 | 0 | 0 |  | 6.1 | r3 | 3.60 | 1.48 | 28.5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 9005 | 0 | 0 |  | 12.1 | r3 | 3.16 | 1.48 | 28.7 |
| crash-primary | 7 crash r1; 45 restart r1 | 16517 | 0 | 0 |  | 3.8 | r3 | 3.45 | 1.64 | 28.5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5879 | 0 | 0 |  | 30.2 | r3 | 1.20 | 0.52 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 388 | 0 | 0 |  | 0.0 | r1 | 12.68 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2860 | 0 | 0 |  | 0.0 | r1 | 12.66 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3166 | 0 | 0 |  | 11.2 | r2 | 12.70 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3248 | 0 | 0 |  | 11.3 | r2 | 12.66 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 577 | 568 | 904 | -4.8 to 3.0 | 6.1 | r1 | 12.77 |  | 0.0 |
