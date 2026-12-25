# redis-sentinel (sentinel-defaults), run 1225-203653

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 453 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 5028 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10664 (10513 to 10722) | 12300 | 0.0 (0.0 to 0.0) | r2 2, r3 3 | 2029 | r1 53237 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 4652 | 40.1 (38.4 to 40.1) | r2 5 |  |  |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16401 | 30.8 (30.6 to 31.5) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16474 | 31.2 (31.0 to 31.4) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 443 | 0 | 0 |  | 0.0 | r1 | 2.49 | 1.19 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4841 | 0 | 0 |  | 0.0 | r1 | 1.94 | 1.27 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12319 | 10664 | 0 | 3.0 to 59.0 | 0.0 | r3 | 2.16 | 1.20 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4735 | 0 | 0 |  | 38.4 | r2 | 2.35 | 1.12 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16368 | 0 | 0 |  | 30.6 | r2 | 2.19 | 1.31 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16181 | 0 | 0 |  | 31.4 | r2 | 2.09 | 1.32 | 0.1 |
| control | none | 453 | 0 | 0 |  | 0.0 | r1 | 2.07 | 1.10 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5028 | 0 | 0 |  | 0.0 | r1 | 2.17 | 1.38 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12300 | 10628 | 0 | 3.0 to 58.9 | 0.0 | r3 | 3.01 | 1.23 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4652 | 0 | 0 |  | 40.1 | r2 | 2.72 | 1.40 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 16392 | 0 | 0 |  | 30.8 | r2 | 2.60 | 1.27 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16335 | 0 | 0 |  | 31.0 | r2 | 2.63 | 1.25 | 0.1 |
| control | none | 451 | 0 | 0 |  | 0.0 | r1 | 2.61 | 1.41 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4804 | 0 | 0 |  | 0.0 | r1 | 2.88 | 1.65 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12247 | 10513 | 0 | 2.9 to 58.4 | 0.0 | r2 | 2.73 | 1.42 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4624 | 0 | 0 |  | 40.1 | r2 | 2.52 | 1.61 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16401 | 0 | 0 |  | 31.5 | r2 | 2.98 | 1.67 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 21917 | 0 | 0 |  | 31.2 | r2 | 3.19 | 1.36 | 28.7 |
| control | none | 5686 | 0 | 0 |  | 0.0 | r1 | 3.29 | 1.29 | 27.7 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 10286 | 0 | 0 |  | 0.0 | r1 | 3.35 | 1.67 | 28.8 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12267 | 10722 | 0 | 3.0 to 58.5 | 0.0 | r3 | 2.76 | 1.25 | 0.3 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4642 | 0 | 0 |  | 38.4 | r2 | 2.89 | 1.23 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 16492 | 0 | 0 |  | 31.1 | r2 | 3.48 | 1.30 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16474 | 0 | 0 |  | 31.2 | r2 | 3.48 | 1.24 | 0.1 |
| control | none | 5857 | 0 | 0 |  | 0.0 | r1 | 2.76 | 1.94 | 28.6 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 10385 | 0 | 0 |  | 0.0 | r1 | 2.66 | 1.70 | 28.7 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12496 | 10710 | 0 | 3.0 to 58.3 | 0.0 | r2 | 2.40 | 1.78 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 9969 | 0 | 0 |  | 40.1 | r2 | 2.59 | 1.57 | 28.7 |
| crash-primary | 7 crash r1; 100 restart r1 | 21934 | 0 | 0 |  | 30.6 | r2 | 1.52 | 0.99 | 29.7 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 21841 | 0 | 0 |  | 31.0 | r2 | 1.52 | 1.05 | 29.6 |
