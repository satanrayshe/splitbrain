# redis-sentinel (sentinel-defaults), run 1225-210701

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 485 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 4881 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10774 (10711 to 10895) | 12642 | 0.0 (0.0 to 0.1) | r2 2, r3 3 | 2055 | r1 53928 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 5357 | 35.7 (32.4 to 35.7) | r2 5 |  |  |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16692 | 30.7 (30.5 to 31.4) | r2 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16501 | 30.9 (30.7 to 31.4) | r2 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 5989 | 0 | 0 |  | 0.0 | r1 | 2.96 | 1.67 | 28.8 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4897 | 0 | 0 |  | 0.0 | r1 | 2.53 | 1.56 | 0.4 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 18045 | 10774 | 0 | 3.0 to 58.6 | 0.0 | r2 | 2.96 | 1.45 | 29.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5424 | 0 | 0 |  | 32.4 | r2 | 3.08 | 1.42 | 0.3 |
| crash-primary | 7 crash r1; 100 restart r1 | 16674 | 0 | 0 |  | 30.7 | r2 | 2.90 | 0.94 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16471 | 0 | 0 |  | 30.9 | r2 | 3.15 | 1.05 | 0.1 |
| control | none | 469 | 0 | 0 |  | 0.0 | r1 | 2.67 | 0.94 | 0.2 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4859 | 0 | 0 |  | 0.0 | r1 | 2.84 | 0.92 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12321 | 10731 | 0 | 3.0 to 58.4 | 0.0 | r3 | 2.92 | 1.45 | 0.2 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4964 | 0 | 0 |  | 35.7 | r2 | 2.87 | 1.39 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 22170 | 0 | 0 |  | 30.8 | r2 | 2.85 | 1.43 | 28.9 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16652 | 0 | 0 |  | 30.9 | r2 | 2.87 | 1.34 | 0.3 |
| control | none | 498 | 0 | 0 |  | 0.0 | r1 | 2.98 | 1.37 | 0.2 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4881 | 0 | 0 |  | 0.0 | r1 | 3.11 | 1.47 | 0.2 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12713 | 10895 | 0 | 3.3 to 59.6 | 0.0 | r3 | 3.92 | 1.44 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5223 | 0 | 0 |  | 35.7 | r2 | 3.06 | 1.07 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16723 | 0 | 0 |  | 30.6 | r2 | 3.56 | 1.31 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16366 | 0 | 0 |  | 31.1 | r2 | 3.41 | 1.23 | 0.1 |
| control | none | 485 | 0 | 0 |  | 0.0 | r1 | 2.90 | 1.28 | 0.3 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4892 | 0 | 0 |  | 0.0 | r1 | 3.55 | 1.04 | 0.2 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12493 | 10711 | 0 | 3.0 to 58.5 | 0.1 | r2 | 3.06 | 1.15 | 0.2 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5357 | 0 | 0 |  | 35.7 | r2 | 3.44 | 0.99 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16692 | 0 | 0 |  | 30.5 | r2 | 2.77 | 1.50 | 0.2 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16501 | 0 | 0 |  | 31.4 | r2 | 3.50 | 1.22 | 0.1 |
| control | none | 467 | 0 | 0 |  | 0.0 | r1 | 3.36 | 1.15 | 0.2 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4849 | 0 | 0 |  | 0.0 | r1 | 3.34 | 1.26 | 0.2 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12642 | 10817 | 0 | 3.0 to 58.9 | 0.0 | r3 | 3.35 | 1.11 | 0.3 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5379 | 0 | 0 |  | 33.4 | r2 | 3.48 | 1.08 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 16440 | 0 | 0 |  | 31.4 | r2 | 1.76 | 0.71 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16641 | 0 | 0 |  | 30.7 | r2 | 1.58 | 0.80 | 0.1 |
