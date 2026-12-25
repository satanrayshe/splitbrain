# redis-sentinel (guarded), run 1225-155411

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after |
|---|---|---:|---:|---:|---:|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 420 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 5 | 0 of 5 | 0 (0 to 0) | 2871 | 0.0 (0.0 to 0.0) | r1 5 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 5 | 0 of 5 | 0 (0 to 0) | 2511 | 13.1 (12.5 to 13.1) | r2 5 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 5 | 0 of 5 | 0 (0 to 0) | 2451 | 13.1 (13.1 to 13.1) | r2 5 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 5 | 5 of 5 | 608 (596 to 612) | 615 | 6.2 (6.1 to 6.2) | r1 5 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 4877 | 4.2 (3.9 to 4.3) | r2 5 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 5 | 0 of 5 | 0 (0 to 0) | 1188 | 0.0 (0.0 to 0.0) | r1 5 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 5 | 0 of 5 | 0 (0 to 0) | 1336 | 0.1 (0.0 to 1.7) | r1 5 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 5 | 5 of 5 | 612 (565 to 792) | 2384 | 11.8 (10.1 to 12.1) | r2 4, r3 1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 5 | 5 of 5 | 456 (254 to 536) | 2096 | 13.9 (13.3 to 14.9) | r2 3, r3 2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 5 | 5 of 5 | 456 (441 to 498) | 2244 | 17.7 (17.6 to 18.0) | r2 3, r3 2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 5 | 5 of 5 | 608 (484 to 613) | 2117 | 23.4 (23.1 to 24.1) | r2 2, r3 3 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 853 | 2.0 (2.0 to 2.1) | r1 5 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3142 | 7.5 (7.5 to 7.5) | r2 5 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 3189 | 12.5 (12.4 to 12.5) | r2 5 |
| crash-primary | 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 11082 | 4.1 (3.8 to 4.3) | r2 5 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 5924 | 30.9 (29.7 to 31.9) | r2 5 |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 420 | 0 | 0 |  | 0.0 | r1 | 1.45 | 0.61 | 0.1 |
| control | none | 426 | 0 | 0 |  | 0.0 | r1 | 1.45 | 0.60 | 0.1 |
| control | none | 419 | 0 | 0 |  | 0.0 | r1 | 1.58 | 0.57 | 0.1 |
| control | none | 423 | 0 | 0 |  | 0.0 | r1 | 1.40 | 0.63 | 0.1 |
| control | none | 416 | 0 | 0 |  | 0.0 | r1 | 1.52 | 0.52 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2871 | 0 | 0 |  | 0.0 | r1 | 1.54 | 0.37 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2874 | 0 | 0 |  | 0.0 | r1 | 1.45 | 0.37 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2885 | 0 | 0 |  | 0.0 | r1 | 1.59 | 0.44 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2867 | 0 | 0 |  | 0.0 | r1 | 1.71 | 0.68 | 0.1 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2870 | 0 | 0 |  | 0.0 | r1 | 1.56 | 0.58 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2355 | 0 | 0 |  | 13.1 | r2 | 1.51 | 0.38 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2544 | 0 | 0 |  | 13.1 | r2 | 1.50 | 0.64 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2752 | 0 | 0 |  | 12.5 | r2 | 1.64 | 0.49 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2511 | 0 | 0 |  | 13.1 | r2 | 1.59 | 0.51 | 0.1 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2370 | 0 | 0 |  | 13.1 | r2 | 1.64 | 0.58 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2407 | 0 | 0 |  | 13.1 | r2 | 1.50 | 0.54 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2451 | 0 | 0 |  | 13.1 | r2 | 1.55 | 0.62 | 0.2 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2593 | 0 | 0 |  | 13.1 | r2 | 1.56 | 0.35 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2467 | 0 | 0 |  | 13.1 | r2 | 1.57 | 0.53 | 0.1 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2393 | 0 | 0 |  | 13.1 | r2 | 1.61 | 0.41 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 799 | 606 | 2536 | -15.1 to 2.9 | 6.2 | r1 | 1.49 | 0.56 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 615 | 608 | 2495 | -15.0 to 3.0 | 6.2 | r1 | 1.62 | 0.41 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 600 | 596 | 2501 | -15.0 to 2.9 | 6.1 | r1 | 1.52 | 0.53 | 0.1 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 809 | 612 | 2503 | -15.2 to 3.0 | 6.2 | r1 | 1.59 | 0.75 | 0.2 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 608 | 608 | 5090 | -28.9 to 3.0 | 6.1 | r1 | 1.30 | 0.32 | 0.2 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4877 | 0 | 0 |  | 4.2 | r2 | 1.47 | 0.58 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4890 | 0 | 0 |  | 4.2 | r2 | 1.44 | 0.53 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4898 | 0 | 0 |  | 4.1 | r2 | 1.49 | 0.55 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4737 | 0 | 0 |  | 3.9 | r2 | 1.65 | 0.57 | 0.1 |
| crash-primary-restart-10s | 3 crash r1; 13 restart r1 | 4645 | 0 | 0 |  | 4.3 | r2 | 1.68 | 0.50 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1186 | 0 | 0 |  | 0.0 | r1 | 1.78 | 0.55 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1175 | 0 | 0 |  | 0.0 | r1 | 1.62 | 0.56 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1188 | 0 | 0 |  | 0.0 | r1 | 1.55 | 0.39 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1189 | 0 | 0 |  | 0.0 | r1 | 1.19 | 0.63 | 0.1 |
| isolate-primary-1s | 3 cut r1\|r2,r3; 4 heal | 1190 | 0 | 0 |  | 0.0 | r1 | 1.53 | 0.49 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1379 | 0 | 0 |  | 0.0 | r1 | 1.46 | 0.52 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1181 | 0 | 0 |  | 1.0 | r1 | 1.57 | 0.53 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1336 | 0 | 0 |  | 0.1 | r1 | 1.53 | 0.48 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1061 | 0 | 0 |  | 1.7 | r1 | 1.55 | 0.62 | 0.1 |
| isolate-primary-2s | 3 cut r1\|r2,r3; 5 heal | 1385 | 0 | 0 |  | 0.0 | r1 | 1.30 | 0.35 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2586 | 792 | 0 | 3.0 to 8.1 | 10.1 | r2 | 1.49 | 0.62 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2384 | 643 | 0 | 3.0 to 8.3 | 10.1 | r2 | 1.48 | 0.42 | 0.2 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2237 | 565 | 0 | 3.0 to 5.9 | 11.8 | r3 | 1.26 | 0.39 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2410 | 604 | 0 | 3.0 to 6.1 | 12.0 | r2 | 1.59 | 0.48 | 0.1 |
| isolate-primary-4s | 3 cut r1\|r2,r3; 7 heal | 2204 | 612 | 0 | 3.0 to 6.1 | 12.1 | r2 | 1.54 | 0.40 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 1840 | 254 | 0 | 3.0 to 4.3 | 14.9 | r3 | 1.45 | 0.53 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2024 | 456 | 0 | 3.0 to 5.3 | 13.9 | r2 | 1.46 | 0.47 | 0.2 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2150 | 536 | 0 | 3.0 to 5.7 | 13.3 | r3 | 1.58 | 0.43 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2133 | 396 | 0 | 3.0 to 5.0 | 14.4 | r2 | 1.67 | 0.55 | 0.1 |
| isolate-primary-6s | 3 cut r1\|r2,r3; 9 heal | 2096 | 516 | 0 | 3.0 to 5.6 | 13.5 | r2 | 1.35 | 0.63 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2187 | 441 | 0 | 3.0 to 5.2 | 18.0 | r2 | 1.63 | 0.63 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2011 | 448 | 0 | 3.0 to 5.3 | 17.9 | r3 | 1.55 | 0.55 | 0.2 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2261 | 456 | 0 | 3.0 to 5.3 | 17.7 | r2 | 1.59 | 0.66 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2244 | 492 | 0 | 3.0 to 5.6 | 17.6 | r3 | 1.74 | 0.52 | 0.1 |
| isolate-primary-10s | 3 cut r1\|r2,r3; 13 heal | 2257 | 498 | 0 | 2.9 to 5.5 | 17.7 | r2 | 1.63 | 0.60 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2025 | 484 | 0 | 3.0 to 5.5 | 24.1 | r3 | 1.64 | 0.58 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2117 | 584 | 0 | 3.0 to 6.0 | 23.5 | r3 | 1.60 | 0.47 | 0.2 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2117 | 608 | 0 | 2.9 to 6.1 | 23.4 | r3 | 1.56 | 0.48 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2132 | 612 | 0 | 3.0 to 6.1 | 23.4 | r2 | 1.58 | 0.48 | 0.1 |
| isolate-primary-15s | 3 cut r1\|r2,r3; 18 heal | 2184 | 613 | 0 | 2.9 to 6.1 | 23.1 | r2 | 1.58 | 0.55 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 841 | 0 | 0 |  | 2.1 | r1 | 1.64 | 0.34 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 857 | 0 | 0 |  | 2.1 | r1 | 1.44 | 0.46 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 859 | 0 | 0 |  | 2.0 | r1 | 1.66 | 0.46 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 853 | 0 | 0 |  | 2.0 | r1 | 1.56 | 0.41 | 0.1 |
| pause-primary-2s | 3 pause r1; 5 resume r1 | 814 | 0 | 0 |  | 2.0 | r1 | 1.57 | 0.59 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3142 | 0 | 0 |  | 7.5 | r2 | 1.40 | 0.54 | 0.2 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3332 | 0 | 0 |  | 7.5 | r2 | 1.34 | 0.46 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3327 | 0 | 0 |  | 7.5 | r2 | 1.56 | 0.56 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3136 | 0 | 0 |  | 7.5 | r2 | 1.40 | 0.56 | 0.1 |
| pause-primary-6s | 3 pause r1; 9 resume r1 | 3134 | 0 | 0 |  | 7.5 | r2 | 1.51 | 0.48 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3189 | 0 | 0 |  | 12.5 | r2 | 1.46 | 0.57 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3175 | 0 | 0 |  | 12.5 | r2 | 1.47 | 0.47 | 0.2 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3355 | 0 | 0 |  | 12.5 | r2 | 1.59 | 0.86 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3118 | 0 | 0 |  | 12.4 | r2 | 1.52 | 0.88 | 0.1 |
| pause-primary-12s | 3 pause r1; 15 resume r1 | 3369 | 0 | 0 |  | 12.4 | r2 | 1.63 | 0.68 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 10842 | 0 | 0 |  | 4.2 | r2 | 1.55 | 0.64 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11082 | 0 | 0 |  | 4.1 | r2 | 1.45 | 0.41 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11146 | 0 | 0 |  | 3.9 | r2 | 1.47 | 0.36 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11190 | 0 | 0 |  | 3.8 | r2 | 1.45 | 0.55 | 0.1 |
| crash-primary | 7 crash r1; 45 restart r1 | 11081 | 0 | 0 |  | 4.3 | r2 | 1.41 | 0.46 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5740 | 0 | 0 |  | 31.9 | r2 | 1.61 | 0.62 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5941 | 0 | 0 |  | 30.8 | r2 | 1.41 | 0.53 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5749 | 0 | 0 |  | 31.8 | r2 | 1.61 | 0.64 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5924 | 0 | 0 |  | 30.9 | r2 | 1.66 | 0.68 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 45 restart r1 | 5931 | 0 | 0 |  | 29.7 | r2 | 0.49 | 0.43 | 0.1 |

## Cold (a new cluster per schedule)

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 388 | 0 | 0 |  | 0.0 | r1 | 12.00 |  | 0.0 |
| isolate-replica-10s | 3 cut r2\|r1,r3; 13 heal | 2904 | 0 | 0 |  | 0.0 | r1 | 11.94 |  | 0.0 |
| unplug-primary-10s | 3 unplug r1; 13 plug r1 | 2188 | 0 | 0 |  | 13.4 | r3 | 11.97 |  | 0.0 |
| hibernate-primary-10s | 3 hibernate r1; 13 wake r1 | 2658 | 0 | 0 |  | 11.5 | r2 | 11.94 |  | 0.0 |
| crash-primary-restart-1s | 3 crash r1; 4 restart r1 | 580 | 576 | 924 | -4.8 to 3.0 | 7.1 | r1 | 11.99 |  | 0.0 |
