import pytest

from splitbrain.overlay import Overlay
from splitbrain.targets.redis_sentinel import RedisSentinel, majority, online_replicas, parse_members, parse_ops


def target(**kw):
    return RedisSentinel(**kw)


def overlay(t):
    return Overlay(t.nodes)


def test_three_servers_and_a_client():
    t = target()
    assert t.servers == ("r1", "r2", "r3") and t.client == "c1" and t.nodes == ("r1", "r2", "r3", "c1")


def test_the_first_server_starts_as_primary_and_the_others_follow_it_by_inner_address():
    t = target()
    o = overlay(t)
    assert "--replicaof" not in t.start("r1", o)
    assert "--replicaof 10.99.0.1 6379" in t.start("r2", o)
    assert "--bind 10.99.0.3" in t.start("r3", o)
    assert "sentinel monitor mymaster 10.99.0.1 6379 2" in t.start("r3", o)
    assert t.start("c1", o) == ""


def test_redis_defaults_unless_a_variant_asks():
    o = overlay(target())
    assert "min-replicas-to-write" not in target().start("r1", o)
    assert "--min-replicas-to-write 1" in target(variant="guarded").start("r1", o)
    with pytest.raises(ValueError):
        target(variant="imaginary")


def test_a_crashed_server_comes_back_the_way_it_was_first_started():
    t = target()
    o = overlay(t)
    assert "pkill -9" in t.crash("r1")
    assert t.restart("r2", o).count("redis-server") >= 1 and "--replicaof 10.99.0.1 6379" in t.restart("r2", o)
    with pytest.raises(ValueError):
        t.crash("c1")


def test_the_majority_of_the_sentinels_names_the_primary():
    assert majority(["10.99.0.2", "10.99.0.2", "10.99.0.1"]) == "10.99.0.2"
    assert majority(["10.99.0.2", "", "10.99.0.2"]) == "10.99.0.2"
    assert majority(["10.99.0.1", "10.99.0.2", ""]) is None
    assert majority(["10.99.0.1", "10.99.0.2", "10.99.0.3"]) is None
    assert majority([]) is None


def test_replicas_that_are_online_are_counted_from_what_the_primary_says():
    info = (
        "role:master\nconnected_slaves:2\nslave0:ip=10.99.0.2,port=6379,state=online,offset=1,lag=0\n"
        "slave1:ip=10.99.0.3,port=6379,state=wait_bgsave,offset=0,lag=0\n"
    )
    assert online_replicas(info) == 1
    assert online_replicas("role:slave\nmaster_link_status:up\n") == -1


def test_the_clients_log_is_read_line_by_line_and_a_torn_last_line_is_left_out():
    text = '{"v": 1, "o": "ok", "s": 1.0, "e": 1.1}\n{"v": 2, "o": "unknown", "s": 2.0, "e": 3.0}\n{"v": 3, "o": "o'
    ops = parse_ops(text)
    assert [(op.value, op.outcome) for op in ops] == [(1, "ok"), (2, "unknown")]


def test_an_outcome_the_checker_does_not_know_is_refused():
    with pytest.raises(ValueError):
        parse_ops('{"v": 1, "o": "maybe", "s": 1.0, "e": 1.1}\n')


def test_the_final_set_is_whole_numbers_one_to_a_line():
    assert parse_members("3\n1\n\n2\n") == {1, 2, 3}
    with pytest.raises(ValueError):
        parse_members("(error) LOADING Redis is loading the dataset in memory\n")


def test_the_workload_is_a_file_put_in_the_client_and_started_against_every_sentinel():
    t = target()
    files = t.files()
    ((path, body),) = files.items()
    assert path.endswith("setadd.py") and b"sadd" in body
    assert "10.99.0.1,10.99.0.2,10.99.0.3" in t.start_workload(overlay(t))


def test_the_machines_can_be_given_less_memory():
    assert RedisSentinel().memory_mib == 128 and RedisSentinel(memory_mib=256).memory_mib == 256
    with pytest.raises(ValueError):
        RedisSentinel(memory_mib=32)


def test_stopping_the_workload_waits_for_the_writer_and_not_for_itself():
    # pgrep -f setadd.py also matched the shell that ran it, so the wait never ended early.
    script = RedisSentinel().stop_workload()
    assert "pgrep -f '[s]etadd.py'" in script


def test_what_is_not_an_address_is_not_a_vote():
    # A sentinel that was too slow leaves the shell's "Terminated" where its answer would be.
    assert majority(["Terminated", "Terminated", "10.99.0.2"]) is None
    assert majority(["10.99.0.2", "Terminated", "10.99.0.2"]) == "10.99.0.2"


def test_the_log_says_which_server_acknowledged_a_write():
    from splitbrain.targets.redis_sentinel import parse_ops

    ops = parse_ops(
        '{"v": 1, "o": "ok", "s": 1.0, "e": 1.1, "to": "10.99.0.2"}\n{"v": 2, "o": "fail", "s": 2, "e": 2.1}\n'
    )
    assert [op.server for op in ops] == ["10.99.0.2", ""]


def test_the_evidence_includes_a_returning_primary_being_made_a_replica():
    from splitbrain.targets.redis_sentinel import RedisSentinel

    assert "convert-to-slave" in RedisSentinel().said()


def test_every_server_watches_for_stalls_of_its_own_clocks():
    from splitbrain.overlay import Overlay
    from splitbrain.targets.redis_sentinel import RedisSentinel, parse_stalls

    target = RedisSentinel()
    assert "/var/log/stalls" in target.start("r1", Overlay(target.nodes))
    assert "/var/log/stalls" in target.stalls()
    # when it was noticed (wall clock), how far the wall clock moved, how far the monotonic clock moved
    assert parse_stalls("1766681740.6 2.450 0.051\nhalf a li") == [(1766681740.6, 2.45, 0.051)]


def test_a_variant_runs_sentinel_with_the_timeouts_it_ships_with():
    from splitbrain.overlay import Overlay
    from splitbrain.suite import default_suite
    from splitbrain.targets.redis_sentinel import RedisSentinel

    target = RedisSentinel(variant="sentinel-defaults")
    conf = target.start("r1", Overlay(target.nodes))
    assert "down-after-milliseconds mymaster 30000" in conf and "failover-timeout mymaster 180000" in conf
    assert "failover-timeout mymaster 10000" in RedisSentinel().start("r1", Overlay(target.nodes))
    # its schedules give a failover that needs 30 s the time to happen
    suite = {s.name: s for s in default_suite(target)}
    assert suite["crash-primary"].length >= 90 and "isolate-primary-45s" in suite
    assert "redis.__version__" in target.versions()


def test_the_watcher_notes_a_clock_that_was_set_as_well_as_one_that_stood_still():
    # A wall clock set by 40 ms, forwards or back, shows as wall and monotonic time disagreeing over one look.
    from splitbrain.targets.redis_sentinel import WATCH

    source = "\n".join(WATCH)
    assert "abs(a - w - (b - m)) > 0.03" in source and "b - m > 0.25" in source
    compile(source, "watch.py", "exec")
