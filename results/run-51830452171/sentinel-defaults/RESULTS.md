# redis-sentinel (sentinel-defaults), run 1225-183932

## By schedule

| schedule | faults (seconds after the fork) | runs | runs that lost writes | lost since the fork: median (range) | acknowledged since the fork (median) | longest silence in s: median (range) | primary after | of the lost, begun after the fault was mended (median) | lost writes were acknowledged by |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| control | none | 5 | 0 of 5 | 0 (0 to 0) | 420 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 5 | 0 of 5 | 0 (0 to 0) | 4854 | 0.0 (0.0 to 0.0) | r1 5 |  |  |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 5 | 5 of 5 | 10765 (10730 to 10805) | 12488 | 0.1 (0.0 to 0.1) | r3 5 | 2034 | r1 53831 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5 | 0 of 5 | 0 (0 to 0) | 5095 | 32.8 (31.9 to 32.8) | r3 5 |  |  |
| crash-primary | 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16640 | 30.9 (30.6 to 31.3) | r3 5 |  |  |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 5 | 0 of 5 | 0 (0 to 0) | 16449 | 30.7 (30.6 to 31.0) | r3 5 |  |  |

## Every trial

| schedule | faults (seconds after the fork) | acknowledged since the fork | lost of those | lost from before the fork | lost window (s) | longest silence (s) | primary after | fork (s) | clock step (s) | TILT wait (s) |
|---|---|---:|---:|---:|---|---:|---|---:|---:|---:|
| control | none | 460 | 0 | 0 |  | 0.0 | r1 | 2.94 | 1.20 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4862 | 0 | 0 |  | 0.0 | r1 | 2.90 | 1.15 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12505 | 10775 | 0 | 3.0 to 58.6 | 0.0 | r3 | 2.85 | 1.15 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5108 | 0 | 0 |  | 32.8 | r3 | 2.56 | 1.14 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16640 | 0 | 0 |  | 30.6 | r3 | 2.76 | 1.24 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16646 | 0 | 0 |  | 30.6 | r3 | 2.77 | 1.16 | 0.1 |
| control | none | 420 | 0 | 0 |  | 0.0 | r1 | 2.77 | 1.21 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4854 | 0 | 0 |  | 0.0 | r1 | 2.76 | 1.42 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12316 | 10756 | 0 | 3.0 to 58.6 | 0.1 | r3 | 3.09 | 1.24 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5302 | 0 | 0 |  | 31.9 | r3 | 2.90 | 1.05 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 16314 | 0 | 0 |  | 31.0 | r3 | 2.98 | 1.04 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16268 | 0 | 0 |  | 31.0 | r3 | 2.87 | 0.89 | 0.1 |
| control | none | 414 | 0 | 0 |  | 0.0 | r1 | 3.17 | 1.52 | 0.1 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 10363 | 0 | 0 |  | 0.0 | r1 | 3.11 | 1.43 | 28.7 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 17995 | 10805 | 0 | 3.0 to 58.9 | 0.0 | r3 | 3.18 | 1.53 | 28.7 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4904 | 0 | 0 |  | 32.8 | r3 | 2.83 | 1.52 | 0.1 |
| crash-primary | 7 crash r1; 100 restart r1 | 21590 | 0 | 0 |  | 31.3 | r3 | 3.08 | 1.13 | 27.7 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16453 | 0 | 0 |  | 31.0 | r3 | 3.28 | 1.11 | 0.1 |
| control | none | 5703 | 0 | 0 |  | 0.0 | r1 | 3.20 | 1.27 | 27.8 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4828 | 0 | 0 |  | 0.0 | r1 | 3.07 | 1.49 | 0.1 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12488 | 10765 | 0 | 3.0 to 58.6 | 0.1 | r3 | 2.74 | 0.98 | 0.1 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 5095 | 0 | 0 |  | 32.8 | r3 | 3.27 | 1.27 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 16405 | 0 | 0 |  | 30.9 | r3 | 3.01 | 1.31 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16449 | 0 | 0 |  | 30.6 | r3 | 3.04 | 1.19 | 0.2 |
| control | none | 414 | 0 | 0 |  | 0.0 | r1 | 3.23 | 1.20 | 0.2 |
| isolate-primary-20s | 3 cut r1\|r2,r3; 23 heal | 4853 | 0 | 0 |  | 0.0 | r1 | 3.24 | 1.37 | 0.2 |
| isolate-primary-45s | 3 cut r1\|r2,r3; 48 heal | 12472 | 10730 | 0 | 2.9 to 58.3 | 0.1 | r3 | 3.19 | 1.30 | 0.2 |
| pause-primary-45s | 3 pause r1; 48 resume r1 | 4868 | 0 | 0 |  | 32.8 | r3 | 3.33 | 1.37 | 0.2 |
| crash-primary | 7 crash r1; 100 restart r1 | 16782 | 0 | 0 |  | 30.7 | r3 | 1.82 | 1.01 | 0.1 |
| stall-replicas-3s-crash-primary | 3 pause r2; 3 pause r3; 6 resume r2; 6 resume r3; 7 crash r1; 100 restart r1 | 16430 | 0 | 0 |  | 30.7 | r3 | 1.93 | 0.88 | 0.1 |
