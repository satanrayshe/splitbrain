# redis-sentinel (guarded), run 1225-183952

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 406 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2925 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2386 | 14.9 (10.3 to 14.9) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 2666 | 10.5 (10.3 to 14.9) | r3 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 593 (588 to 608) | 768 | 6.2 (6.1 to 7.2) | r1 5 | 0 | r1 2983 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4862 | 4.3 (4.3 to 4.4) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1184 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1373 | 0.0 (0.0 to 2.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 519 (412 to 812) | 2188 | 12.0 (10.1 to 13.1) | r3 5 | 0 | r1 2806 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 547 (472 to 580) | 2248 | 13.3 (13.2 to 13.8) | r3 5 | 0 | r1 2653 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 524 (428 to 608) | 2161 | 17.5 (17.0 to 18.4) | r3 5 | 0 | r1 2645 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 580 (520 to 664) | 2233 | 23.2 (22.9 to 23.7) | r3 5 | 0 | r1 2914 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 829 | 2.6 (2.6 to 2.6) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3255 | 7.0 (7.0 to 7.0) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3185 | 12.1 (12.0 to 12.1) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11070 | 4.3 (3.8 to 4.4) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5701 | 30.1 (29.9 to 31.7) | r3 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 426 | 0 | 0 |  | 0.0 | r1 | 1.73 | 0.70 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2930 | 0 | 0 |  | 0.0 | r1 | 1.60 | 0.63 | 0.2 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3052 | 0 | 0 |  | 10.3 | r3 | 1.80 | 0.72 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2611 | 0 | 0 |  | 10.5 | r3 | 1.77 | 0.66 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 610 | 602 | 7411 | -41.5 to 3.0 | 6.1 | r1 | 1.58 | 0.76 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4862 | 0 | 0 |  | 4.3 | r3 | 1.88 | 0.81 | 0.0 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1180 | 0 | 0 |  | 0.0 | r1 | 1.97 | 0.77 | 0.0 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 997 | 0 | 0 |  | 2.0 | r1 | 1.76 | 0.67 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2277 | 481 | 0 | 3.0 to 5.5 | 12.6 | r3 | 1.57 | 0.94 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2248 | 482 | 0 | 3.0 to 5.5 | 13.8 | r3 | 1.65 | 0.74 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2177 | 428 | 0 | 3.0 to 5.2 | 18.1 | r3 | 1.88 | 0.81 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2368 | 568 | 0 | 3.0 to 5.9 | 23.2 | r3 | 1.61 | 0.77 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 829 | 0 | 0 |  | 2.6 | r1 | 1.74 | 0.81 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3245 | 0 | 0 |  | 7.0 | r3 | 1.50 | 0.94 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3182 | 0 | 0 |  | 12.1 | r3 | 1.54 | 0.80 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11060 | 0 | 0 |  | 4.3 | r3 | 1.67 | 0.68 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5701 | 0 | 0 |  | 29.9 | r3 | 1.87 | 0.72 | 0.1 |
| control | none | 405 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.69 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2925 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.67 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2013 | 0 | 0 |  | 14.9 | r3 | 2.02 | 0.67 | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3282 | 0 | 0 |  | 10.3 | r3 | 1.74 | 0.72 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 804 | 608 | 766 | -6.1 to 3.0 | 6.1 | r1 | 1.69 | 0.73 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4879 | 0 | 0 |  | 4.3 | r3 | 1.64 | 0.73 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1193 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.72 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1380 | 0 | 0 |  | 0.0 | r1 | 1.64 | 0.66 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2001 | 412 | 0 | 3.0 to 5.1 | 13.1 | r3 | 1.74 | 0.79 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2146 | 547 | 0 | 3.0 to 5.8 | 13.3 | r3 | 1.85 | 0.69 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2401 | 608 | 0 | 3.0 to 6.1 | 17.0 | r3 | 1.70 | 0.71 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2405 | 664 | 0 | 3.0 to 6.4 | 22.9 | r3 | 1.57 | 1.03 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 831 | 0 | 0 |  | 2.6 | r1 | 1.78 | 0.93 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3444 | 0 | 0 |  | 7.0 | r3 | 1.76 | 0.89 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3185 | 0 | 0 |  | 12.1 | r3 | 1.60 | 0.95 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10877 | 0 | 0 |  | 4.3 | r3 | 1.60 | 0.64 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5690 | 0 | 0 |  | 31.1 | r3 | 1.63 | 0.60 | 0.1 |
| control | none | 404 | 0 | 0 |  | 0.0 | r1 | 1.69 | 0.64 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2927 | 0 | 0 |  | 0.0 | r1 | 1.69 | 0.56 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2386 | 0 | 0 |  | 14.9 | r3 | 1.74 | 0.57 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2432 | 0 | 0 |  | 14.9 | r3 | 1.74 | 0.60 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 777 | 593 | 10416 | -56.1 to 3.0 | 6.2 | r1 | 1.75 | 0.82 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4862 | 0 | 0 |  | 4.3 | r3 | 1.87 | 0.67 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1184 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.75 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1373 | 0 | 0 |  | 0.0 | r1 | 1.54 | 0.77 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2188 | 519 | 0 | 3.0 to 7.7 | 10.1 | r3 | 1.69 | 0.70 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2360 | 580 | 0 | 3.0 to 6.0 | 13.2 | r3 | 1.71 | 0.69 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2118 | 517 | 0 | 3.0 to 5.6 | 18.4 | r3 | 1.64 | 0.62 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2050 | 520 | 0 | 3.0 to 5.7 | 23.7 | r3 | 1.74 | 0.77 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 714 | 0 | 0 |  | 2.6 | r1 | 1.82 | 0.70 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3239 | 0 | 0 |  | 7.0 | r3 | 1.84 | 0.77 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3386 | 0 | 0 |  | 12.1 | r3 | 1.69 | 0.75 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11070 | 0 | 0 |  | 4.4 | r3 | 1.66 | 0.75 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5917 | 0 | 0 |  | 29.9 | r3 | 1.73 | 0.63 | 0.1 |
| control | none | 406 | 0 | 0 |  | 0.0 | r1 | 1.94 | 0.77 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2922 | 0 | 0 |  | 0.0 | r1 | 1.70 | 0.80 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3235 | 0 | 0 |  | 10.3 | r3 | 1.53 | 0.73 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2666 | 0 | 0 |  | 10.5 | r3 | 1.72 | 0.59 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 768 | 592 | 7680 | -41.6 to 3.0 | 7.2 | r1 | 1.57 | 0.60 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4841 | 0 | 0 |  | 4.4 | r3 | 1.82 | 0.94 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1186 | 0 | 0 |  | 0.0 | r1 | 1.74 | 0.93 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1376 | 0 | 0 |  | 0.0 | r1 | 1.77 | 1.02 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2565 | 812 | 0 | 3.0 to 8.2 | 10.1 | r3 | 1.88 | 0.91 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2360 | 572 | 0 | 3.0 to 5.9 | 13.2 | r3 | 1.54 | 0.69 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2161 | 568 | 0 | 3.0 to 5.9 | 17.2 | r3 | 1.69 | 0.61 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2171 | 582 | 0 | 3.0 to 6.0 | 23.2 | r3 | 1.72 | 0.64 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 835 | 0 | 0 |  | 2.6 | r1 | 1.71 | 0.54 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3255 | 0 | 0 |  | 7.0 | r3 | 1.43 | 0.57 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3185 | 0 | 0 |  | 12.1 | r3 | 1.62 | 0.65 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11095 | 0 | 0 |  | 4.2 | r3 | 1.65 | 0.66 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5497 | 0 | 0 |  | 30.1 | r3 | 1.65 | 0.67 | 0.1 |
| control | none | 408 | 0 | 0 |  | 0.0 | r1 | 1.76 | 0.76 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2920 | 0 | 0 |  | 0.0 | r1 | 1.71 | 0.67 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2215 | 0 | 0 |  | 14.9 | r3 | 1.75 | 0.67 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3269 | 0 | 0 |  | 10.3 | r3 | 1.52 | 0.60 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 590 | 588 | 565 | -5.0 to 3.0 | 6.3 | r1 | 1.65 | 0.68 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4840 | 0 | 0 |  | 4.3 | r3 | 1.68 | 0.86 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1176 | 0 | 0 |  | 0.0 | r1 | 1.71 | 0.83 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1372 | 0 | 0 |  | 0.0 | r1 | 1.88 | 0.70 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2000 | 582 | 0 | 3.0 to 6.0 | 12.0 | r3 | 1.75 | 0.80 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2078 | 472 | 0 | 3.0 to 5.4 | 13.7 | r3 | 1.77 | 0.81 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2134 | 524 | 0 | 3.0 to 5.7 | 17.5 | r3 | 1.73 | 0.75 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2233 | 580 | 0 | 3.0 to 6.0 | 23.2 | r3 | 1.74 | 0.71 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 827 | 0 | 0 |  | 2.6 | r1 | 1.68 | 0.72 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3465 | 0 | 0 |  | 7.0 | r3 | 1.69 | 0.76 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3404 | 0 | 0 |  | 12.0 | r3 | 1.79 | 0.76 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11162 | 0 | 0 |  | 3.8 | r3 | 1.80 | 0.77 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5751 | 0 | 0 |  | 31.7 | r3 | 0.58 | 0.30 | 0.0 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 392 | 0 | 0 |  | 0.0 | r1 | 11.93 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2908 | 0 | 0 |  | 0.0 | r1 | 11.91 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2637 | 1 | 0 | 17.5 to 17.5 | 12.7 | r2 | 12.07 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3413 | 0 | 0 |  | 11.2 | r2 | 12.02 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 584 | 580 | 928 | -4.8 to 3.0 | 7.1 | r1 | 11.97 |  | 0.0 |
