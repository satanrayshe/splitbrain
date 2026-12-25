#!/usr/bin/env python3
"""Adds unique integers to one Redis set through Sentinel, and writes down what it was told about each.

Runs inside the client machine. One line of JSON per write:

    {"v": 17, "o": "ok", "s": 1766670000.1, "e": 1766670000.2}

o is "ok" when the primary answered, "fail" when the write was certainly refused, and "unknown" when no answer
came: such a write may have been applied.

usage: setadd.py SENTINEL,SENTINEL,... THREADS SECONDS_BETWEEN_WRITES
"""

import json
import os
import sys
import threading
import time

import redis
from redis.sentinel import MasterNotFoundError, Sentinel

KEY = "splitbrain"
SERVICE = "mymaster"
LOG = "/var/log/splitbrain/ops.jsonl"
STOP = "/tmp/splitbrain-stop"

sentinels = [(host, 26379) for host in sys.argv[1].split(",")]
threads = int(sys.argv[2])
gap = float(sys.argv[3])

os.makedirs(os.path.dirname(LOG), exist_ok=True)
log = open(LOG, "a", buffering=1)  # noqa: SIM115 - open for the life of the program
writing = threading.Lock()


def note(value, outcome, start, to=""):
    line = json.dumps({"v": value, "o": outcome, "s": round(start, 4), "e": round(time.time(), 4), "to": to})
    with writing:
        log.write(line + "\n")


def writer(number):
    sentinel = Sentinel(sentinels, socket_timeout=0.4, sentinel_kwargs={"socket_timeout": 0.3})
    primary = sentinel.master_for(SERVICE, socket_timeout=1.0, socket_connect_timeout=0.5)
    value = number + 1  # each writer has its own values: number+1, number+1+threads, ...
    while not os.path.exists(STOP):
        start, to = time.time(), ""
        try:
            primary.sadd(KEY, value)
            outcome = "ok"
            to = (getattr(primary.connection_pool, "master_address", None) or ("",))[0]  # who answered
        except (redis.exceptions.ResponseError, MasterNotFoundError):
            outcome = "fail"  # READONLY, NOREPLICAS, or no primary to send it to: not applied
        except Exception:  # timeouts and broken connections: it may have been applied
            outcome = "unknown"
        note(value, outcome, start, to)
        value += threads
        time.sleep(gap)


writers = [threading.Thread(target=writer, args=(number,)) for number in range(threads)]
for one in writers:
    one.start()
for one in writers:
    one.join()  # each ends after the write it was in when the stop file appeared: every write sent is noted
log.flush()
