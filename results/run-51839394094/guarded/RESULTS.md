# redis-sentinel (guarded), run 1225-195437

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 430 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2942 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2696 | 11.5 (10.5 to 11.5) | r3 5 |  |  |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 3556 | 10.5 (10.5 to 12.5) | r3 5 |  |  |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 612 (609 to 613) | 785 | 7.1 (6.2 to 7.3) | r1 5 | 0 | r1 3057 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4681 | 4.3 (3.6 to 4.3) | r3 5 |  |  |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1197 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1394 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 468 (373 to 628) | 2437 | 12.3 (11.8 to 12.9) | r3 5 | 0 | r1 2476 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 450 (376 to 700) | 2357 | 13.8 (12.7 to 14.3) | r3 5 | 0 | r1 2510 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 464 (388 to 510) | 2184 | 18.3 (17.6 to 18.6) | r3 5 | 0 | r1 2274 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 477 (408 to 604) | 2225 | 23.4 (22.7 to 24.0) | r3 5 | 0 | r1 2426 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 880 | 2.2 (2.2 to 2.2) | r1 5 |  |  |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3230 | 6.2 (6.0 to 6.2) | r3 5 |  |  |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3462 | 12.5 (12.5 to 12.5) | r3 5 |  |  |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11093 | 4.3 (3.5 to 4.3) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5849 | 30.2 (29.6 to 31.3) | r3 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 424 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.60 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2942 | 0 | 0 |  | 0.0 | r1 | 1.70 | 0.54 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2696 | 0 | 0 |  | 11.5 | r3 | 1.72 | 0.63 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3556 | 0 | 0 |  | 10.5 | r3 | 1.69 | 0.58 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 628 | 612 | 7698 | -43.0 to 3.0 | 7.1 | r1 | 1.61 | 0.66 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4676 | 0 | 0 |  | 4.3 | r3 | 1.53 | 0.66 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1196 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.61 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1394 | 0 | 0 |  | 0.0 | r1 | 1.61 | 0.77 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2455 | 587 | 0 | 3.0 to 6.0 | 11.8 | r3 | 1.80 | 0.69 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2170 | 376 | 0 | 3.0 to 4.9 | 14.3 | r3 | 1.70 | 0.67 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2184 | 388 | 0 | 3.0 to 5.0 | 18.2 | r3 | 1.79 | 0.73 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2225 | 408 | 0 | 3.0 to 5.1 | 24.0 | r3 | 1.70 | 0.73 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 883 | 0 | 0 |  | 2.2 | r1 | 1.68 | 0.77 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3242 | 0 | 0 |  | 6.0 | r3 | 1.73 | 0.69 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3259 | 0 | 0 |  | 12.5 | r3 | 1.67 | 0.72 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11076 | 0 | 0 |  | 4.3 | r3 | 1.67 | 0.71 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5849 | 0 | 0 |  | 30.2 | r3 | 1.76 | 0.76 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 2.04 | 0.76 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2942 | 0 | 0 |  | 0.0 | r1 | 1.95 | 0.82 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3520 | 0 | 0 |  | 10.5 | r3 | 1.89 | 0.77 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3372 | 0 | 0 |  | 10.5 | r3 | 1.76 | 0.75 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 807 | 611 | 688 | -5.8 to 2.9 | 7.2 | r1 | 1.69 | 0.70 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4681 | 0 | 0 |  | 4.3 | r3 | 1.68 | 0.64 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1199 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.68 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1400 | 0 | 0 |  | 0.0 | r1 | 1.75 | 0.85 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2369 | 468 | 0 | 3.0 to 5.4 | 12.3 | r3 | 2.08 | 0.74 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2059 | 450 | 0 | 3.0 to 5.3 | 13.8 | r3 | 1.84 | 0.67 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2112 | 464 | 0 | 3.0 to 5.4 | 18.5 | r3 | 1.95 | 0.70 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2097 | 477 | 0 | 3.0 to 5.4 | 23.6 | r3 | 1.69 | 0.90 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 873 | 0 | 0 |  | 2.2 | r1 | 1.94 | 1.05 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3020 | 0 | 0 |  | 6.2 | r3 | 1.64 | 1.02 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3462 | 0 | 0 |  | 12.5 | r3 | 1.70 | 1.02 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11093 | 0 | 0 |  | 4.3 | r3 | 1.63 | 0.57 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5678 | 0 | 0 |  | 30.2 | r3 | 1.69 | 0.60 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 1.55 | 0.59 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2944 | 0 | 0 |  | 0.0 | r1 | 1.66 | 0.57 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2514 | 0 | 0 |  | 11.5 | r3 | 1.56 | 0.66 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3570 | 0 | 0 |  | 10.5 | r3 | 1.83 | 0.69 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 804 | 612 | 10183 | -54.9 to 3.0 | 6.2 | r1 | 1.75 | 0.62 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4891 | 0 | 0 |  | 4.2 | r3 | 1.73 | 0.78 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1401 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.64 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1394 | 0 | 0 |  | 0.0 | r1 | 1.67 | 0.66 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2089 | 420 | 0 | 3.0 to 5.1 | 12.7 | r3 | 1.68 | 0.72 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2357 | 604 | 0 | 3.0 to 6.1 | 13.3 | r3 | 1.72 | 0.66 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 1963 | 508 | 0 | 3.1 to 5.7 | 18.3 | r3 | 1.72 | 0.76 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2321 | 519 | 0 | 3.0 to 5.7 | 23.4 | r3 | 1.75 | 0.77 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 880 | 0 | 0 |  | 2.2 | r1 | 1.67 | 0.76 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3230 | 0 | 0 |  | 6.0 | r3 | 1.70 | 0.77 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3468 | 0 | 0 |  | 12.5 | r3 | 1.82 | 0.63 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11249 | 0 | 0 |  | 3.5 | r3 | 1.82 | 0.70 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5987 | 0 | 0 |  | 29.6 | r3 | 1.85 | 0.70 | 0.1 |
| control | none | 430 | 0 | 0 |  | 0.0 | r1 | 1.64 | 0.74 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2933 | 0 | 0 |  | 0.0 | r1 | 1.80 | 0.64 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 3526 | 0 | 0 |  | 10.5 | r3 | 1.68 | 0.67 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3753 | 0 | 0 |  | 10.5 | r3 | 1.87 | 0.66 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 785 | 613 | 7673 | -42.0 to 3.0 | 6.3 | r1 | 1.78 | 0.64 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5207 | 0 | 0 |  | 3.6 | r3 | 1.68 | 0.69 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1197 | 0 | 0 |  | 0.0 | r1 | 1.81 | 0.82 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1389 | 0 | 0 |  | 0.0 | r1 | 1.87 | 0.67 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2437 | 628 | 0 | 3.0 to 6.2 | 11.9 | r3 | 1.84 | 0.80 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2474 | 700 | 0 | 3.0 to 6.6 | 12.7 | r3 | 1.85 | 0.83 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2317 | 510 | 0 | 3.0 to 5.6 | 17.6 | r3 | 1.77 | 0.65 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2195 | 418 | 0 | 3.0 to 5.1 | 23.3 | r3 | 1.72 | 0.85 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 876 | 0 | 0 |  | 2.2 | r1 | 1.87 | 0.74 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3213 | 0 | 0 |  | 6.2 | r3 | 1.78 | 0.72 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3653 | 0 | 0 |  | 12.5 | r3 | 1.73 | 0.73 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10880 | 0 | 0 |  | 4.3 | r3 | 1.67 | 0.77 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5953 | 0 | 0 |  | 29.8 | r3 | 1.94 | 0.78 | 0.1 |
| control | none | 422 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.57 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2924 | 0 | 0 |  | 0.0 | r1 | 1.68 | 0.60 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2512 | 0 | 0 |  | 11.5 | r3 | 1.65 | 0.61 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2198 | 0 | 0 |  | 12.5 | r3 | 1.64 | 0.63 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 617 | 609 | 1353 | -9.3 to 3.0 | 7.3 | r1 | 1.70 | 0.82 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4657 | 0 | 0 |  | 4.3 | r3 | 1.93 | 0.69 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1188 | 0 | 0 |  | 0.0 | r1 | 1.78 | 0.71 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1388 | 0 | 0 |  | 0.0 | r1 | 1.78 | 0.68 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2458 | 373 | 0 | 3.0 to 4.9 | 12.9 | r3 | 1.75 | 0.72 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2427 | 380 | 0 | 3.0 to 4.9 | 14.1 | r3 | 1.80 | 0.83 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2396 | 404 | 0 | 3.0 to 5.0 | 18.6 | r3 | 1.73 | 0.71 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2383 | 604 | 0 | 3.0 to 6.1 | 22.7 | r3 | 1.87 | 0.74 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 1086 | 0 | 0 |  | 2.2 | r1 | 1.71 | 0.80 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3423 | 0 | 0 |  | 6.2 | r3 | 2.00 | 0.84 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3308 | 0 | 0 |  | 12.5 | r3 | 1.92 | 0.81 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11095 | 0 | 0 |  | 4.3 | r3 | 1.82 | 0.71 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5820 | 0 | 0 |  | 31.3 | r3 | 0.78 | 0.72 | 0.0 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 392 | 0 | 0 |  | 0.0 | r1 | 11.97 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2908 | 0 | 0 |  | 0.0 | r1 | 11.95 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2634 | 0 | 0 |  | 11.4 | r2 | 11.99 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 3154 | 0 | 0 |  | 10.7 | r3 | 11.99 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 584 | 580 | 936 | -4.8 to 3.0 | 7.1 | r1 | 11.99 |  | 0.0 |
