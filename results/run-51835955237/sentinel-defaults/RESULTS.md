# redis-sentinel (sentinel-defaults), run 1225-192510

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 436 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 4829 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10705 (10576 to 10796) | 12400 | 0.0 (0.0 to 0.1) | r3 5 | 2072 | r1 53397 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 5208 | 34.0 (31.8 to 34.0) | r3 5 |  |  |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16342 | 31.4 (30.7 to 32.2) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16322 | 30.8 (30.6 to 31.4) | r3 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 436 | 0 | 0 |  | 0.0 | r1 | 2.24 | 0.87 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4801 | 0 | 0 |  | 0.0 | r1 | 2.20 | 0.90 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12296 | 10716 | 0 | 3.0 to 59.4 | 0.0 | r3 | 1.93 | 0.95 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5439 | 0 | 0 |  | 31.8 | r3 | 2.32 | 1.11 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16456 | 0 | 0 |  | 30.7 | r3 | 2.55 | 1.04 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16287 | 0 | 0 |  | 30.6 | r3 | 2.33 | 1.22 | 0.1 |
| control | none | 429 | 0 | 0 |  | 0.0 | r1 | 2.42 | 1.36 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4831 | 0 | 0 |  | 0.0 | r1 | 2.25 | 1.26 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12400 | 10796 | 0 | 3.0 to 59.3 | 0.1 | r3 | 2.16 | 1.08 | 0.2 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4967 | 0 | 0 |  | 34.0 | r3 | 2.45 | 1.15 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16225 | 0 | 0 |  | 31.0 | r3 | 2.40 | 1.12 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16262 | 0 | 0 |  | 30.8 | r3 | 2.19 | 1.15 | 0.1 |
| control | none | 436 | 0 | 0 |  | 0.0 | r1 | 2.28 | 1.42 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4829 | 0 | 0 |  | 0.0 | r1 | 2.15 | 1.45 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12353 | 10604 | 0 | 3.2 to 58.6 | 0.0 | r3 | 2.13 | 1.32 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5208 | 0 | 0 |  | 34.0 | r3 | 2.08 | 1.24 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16342 | 0 | 0 |  | 31.4 | r3 | 2.52 | 1.11 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16459 | 0 | 0 |  | 30.8 | r3 | 2.35 | 1.11 | 0.2 |
| control | none | 439 | 0 | 0 |  | 0.0 | r1 | 2.67 | 1.11 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4830 | 0 | 0 |  | 0.0 | r1 | 2.69 | 1.58 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 18033 | 10705 | 0 | 3.0 to 58.9 | 0.0 | r3 | 2.79 | 1.58 | 28.8 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5173 | 0 | 0 |  | 34.0 | r3 | 2.77 | 1.22 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 15979 | 0 | 0 |  | 32.2 | r3 | 2.77 | 1.41 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16322 | 0 | 0 |  | 31.4 | r3 | 2.75 | 1.44 | 0.1 |
| control | none | 438 | 0 | 0 |  | 0.0 | r1 | 2.57 | 1.01 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4808 | 0 | 0 |  | 0.0 | r1 | 2.69 | 1.55 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 17600 | 10576 | 0 | 3.0 to 58.4 | 0.0 | r3 | 2.77 | 1.29 | 28.9 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 10689 | 0 | 0 |  | 33.9 | r3 | 3.03 | 1.50 | 28.8 |
| crash-primary | 7 crash r1; 100 restart r1 | 22007 | 0 | 0 |  | 31.4 | r3 | 1.45 | 0.96 | 29.7 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 22013 | 0 | 0 |  | 31.3 | r3 | 1.32 | 0.95 | 29.6 |
