# redis-sentinel (sentinel-defaults), run 1225-195426

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 442 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 4881 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10760 (10703 to 10935) | 12481 | 0.1 (0.0 to 0.1) | r2 4, r3 1 | 2036 | r1 53932 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 1 of 5 | 0 (0 to 1) | 4949 | 33.6 (31.7 to 33.6) | r2 5 | 0 | r1 1 |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16392 | 31.1 (30.9 to 31.2) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16447 | 31.0 (30.5 to 31.2) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 442 | 0 | 0 |  | 0.0 | r1 | 2.07 | 1.02 | 0.2 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4877 | 0 | 0 |  | 0.0 | r1 | 2.17 | 1.23 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12481 | 10783 | 0 | 3.0 to 58.8 | 0.0 | r2 | 2.08 | 1.04 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4927 | 0 | 0 |  | 33.6 | r2 | 2.04 | 1.02 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16392 | 0 | 0 |  | 30.9 | r2 | 1.97 | 1.25 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16338 | 0 | 0 |  | 31.2 | r2 | 2.15 | 1.04 | 0.1 |
| control | none | 447 | 0 | 0 |  | 0.0 | r1 | 1.98 | 1.11 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4892 | 0 | 0 |  | 0.0 | r1 | 2.08 | 1.03 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12513 | 10935 | 0 | 2.9 to 59.4 | 0.0 | r2 | 2.27 | 1.01 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4597 | 0 | 0 |  | 33.3 | r2 | 2.24 | 1.03 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16319 | 0 | 0 |  | 31.2 | r2 | 2.25 | 1.01 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16447 | 0 | 0 |  | 30.5 | r2 | 2.30 | 1.06 | 0.1 |
| control | none | 445 | 0 | 0 |  | 0.0 | r1 | 2.16 | 0.90 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4896 | 0 | 0 |  | 0.0 | r1 | 2.24 | 0.95 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12520 | 10751 | 0 | 3.1 to 58.6 | 0.1 | r3 | 2.34 | 1.16 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4954 | 0 | 0 |  | 33.6 | r2 | 2.26 | 0.92 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16381 | 0 | 0 |  | 30.9 | r2 | 2.27 | 1.04 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16552 | 0 | 0 |  | 31.2 | r2 | 2.39 | 0.93 | 0.1 |
| control | none | 432 | 0 | 0 |  | 0.0 | r1 | 2.28 | 0.96 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4856 | 0 | 0 |  | 0.0 | r1 | 2.38 | 1.13 | 0.2 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12269 | 10760 | 0 | 3.0 to 58.5 | 0.1 | r2 | 2.34 | 1.24 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4949 | 0 | 0 |  | 33.6 | r2 | 2.29 | 1.01 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16541 | 0 | 0 |  | 31.1 | r2 | 2.33 | 1.03 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16565 | 0 | 0 |  | 30.9 | r2 | 2.39 | 1.20 | 0.2 |
| control | none | 441 | 0 | 0 |  | 0.0 | r1 | 2.34 | 1.13 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4881 | 0 | 0 |  | 0.0 | r1 | 2.51 | 1.27 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12279 | 10703 | 0 | 3.0 to 58.3 | 0.1 | r2 | 2.59 | 1.08 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5084 | 1 | 0 | 3.4 to 3.4 | 31.7 | r2 | 2.60 | 1.41 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16593 | 0 | 0 |  | 31.1 | r2 | 1.34 | 0.87 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16368 | 0 | 0 |  | 31.0 | r2 | 1.43 | 0.94 | 0.1 |
