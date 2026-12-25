import pytest

from splitbrain.overlay import Overlay


def three():
    return Overlay(["r1", "r2", "c1"])


def test_every_node_has_an_inner_address_and_a_hardware_address_of_its_own():
    overlay = three()
    assert [overlay.inner(n) for n in overlay.nodes] == ["10.99.0.1", "10.99.0.2", "10.99.0.3"]
    assert len({overlay.mac(n) for n in overlay.nodes}) == 3


def test_setup_gives_the_node_its_inner_address_and_knows_each_peer_without_asking():
    script = three().setup("r2")
    assert "type vxlan id 7 dstport 4789 nolearning" in script
    assert "ip addr add 10.99.0.2/24 dev vx0" in script
    assert "ip neigh replace 10.99.0.1 lladdr 02:53:42:00:00:01 dev vx0 nud permanent" in script
    assert "ip neigh replace 10.99.0.3 lladdr 02:53:42:00:00:03 dev vx0 nud permanent" in script
    assert "10.99.0.2 lladdr" not in script


def test_stitch_points_a_node_at_where_each_peer_is_now_and_never_at_itself():
    real = {"r1": "10.64.0.7", "r2": "10.64.0.8", "c1": "10.64.0.9"}
    script = three().stitch("r1", real)
    assert "bridge fdb replace 02:53:42:00:00:02 dev vx0 dst 10.64.0.8 self permanent" in script
    assert "bridge fdb replace 02:53:42:00:00:03 dev vx0 dst 10.64.0.9 self permanent" in script
    assert "10.64.0.7" not in script


def test_a_cut_peer_is_forgotten_and_the_others_stay():
    real = {"r1": "10.64.0.7", "r2": "10.64.0.8", "c1": "10.64.0.9"}
    script = three().stitch("r1", real, cut={"r2"})
    assert "bridge fdb del 02:53:42:00:00:02 dev vx0 self" in script
    assert "dst 10.64.0.8" not in script
    assert "dst 10.64.0.9" in script


def test_a_peer_with_no_real_address_now_is_forgotten():
    script = three().stitch("r1", {"r1": "10.64.0.7", "c1": "10.64.0.9"})
    assert "bridge fdb del 02:53:42:00:00:02 dev vx0 self" in script


@pytest.mark.parametrize("bad", ["10.64.0.8; rm -rf /", "$(reboot)", "not-an-address", "10.64.0"])
def test_a_real_address_that_is_not_one_is_refused_before_it_reaches_a_shell(bad):
    with pytest.raises(ValueError):
        three().stitch("r1", {"r2": bad})


@pytest.mark.parametrize("bad", ["r1; reboot", "", "R 1", "a" * 40])
def test_a_node_name_that_could_not_be_a_host_name_is_refused(bad):
    with pytest.raises(ValueError):
        Overlay(["r1", bad])


def test_names_are_unique_and_there_is_room_for_them():
    with pytest.raises(ValueError):
        Overlay(["r1", "r1"])
    with pytest.raises(ValueError):
        Overlay([f"n{i}" for i in range(254)])


def test_hosts_lines_name_every_node_by_its_inner_address():
    assert three().hosts() == "10.99.0.1 r1\n10.99.0.2 r2\n10.99.0.3 c1\n"


def test_a_stitch_stops_at_the_first_peer_it_cannot_point_at():
    # Joined with ';' a failed line was hidden by the next one's success, and the universe ran with a partition
    # nobody had scheduled.
    script = Overlay(("a", "b", "c")).stitch("a", {"b": "10.64.0.2", "c": "10.64.0.3"})
    assert script.count("bridge fdb replace") == 2 and " && " in script and ";" not in script
    cut = Overlay(("a", "b", "c")).stitch("a", {"b": "10.64.0.2", "c": "10.64.0.3"}, cut={"b"})
    assert "(bridge fdb del" in cut and "|| true) && bridge fdb replace" in cut
