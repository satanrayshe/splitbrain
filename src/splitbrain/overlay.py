"""The addresses a cluster keeps when it is forked.

virtax gives every net an address no other net in the cluster has, so a copy of a machine cannot keep the address
its original still holds. The nodes therefore talk over a VXLAN device inside each guest, with inner addresses that
are part of the captured memory. A fork only has to tell each guest where its peers' outer addresses are now: one
`bridge fdb replace` per peer. Sockets between nodes are bound to inner addresses and stay open across the fork.

The same table is the partition tool: a node that forgets a peer's entry can no longer send to it.
"""

from __future__ import annotations

import ipaddress
import re
from collections.abc import Collection, Mapping, Sequence

DEVICE = "vx0"
VNI = 7
PORT = 4789
SUBNET = "10.99.0"
MTU = 1400
_NAME = re.compile(r"[a-z][a-z0-9-]{0,30}")


class Overlay:
    """The inner network of one cluster: who is in it, in a fixed order."""

    def __init__(self, nodes: Sequence[str]) -> None:
        for name in nodes:
            if not isinstance(name, str) or not _NAME.fullmatch(name):
                raise ValueError(f"{name!r} is not a node name (a lower-case letter, then letters, digits or -)")
        if len(set(nodes)) != len(nodes):
            raise ValueError("node names must differ")
        if len(nodes) > 253:
            raise ValueError("the inner network has room for 253 nodes")
        self.nodes: tuple[str, ...] = tuple(nodes)
        self._number = {name: index + 1 for index, name in enumerate(self.nodes)}

    def inner(self, node: str) -> str:
        return f"{SUBNET}.{self._number[node]}"

    def mac(self, node: str) -> str:
        return f"02:53:42:00:00:{self._number[node]:02x}"

    def peers(self, node: str) -> tuple[str, ...]:
        return tuple(name for name in self.nodes if name != node)

    def hosts(self) -> str:
        """Lines for /etc/hosts."""
        return "".join(f"{self.inner(name)} {name}\n" for name in self.nodes)

    def setup(self, node: str) -> str:
        """Run once in a new guest: makes the device and tells it every peer's hardware address, so nothing is ever
        asked on the wire (ARP would go nowhere: the device learns nothing and floods nothing)."""
        lines = [
            f"ip link add {DEVICE} type vxlan id {VNI} dstport {PORT} nolearning",
            f"ip link set {DEVICE} address {self.mac(node)} mtu {MTU} up",
            f"ip addr add {self.inner(node)}/24 dev {DEVICE}",
        ]
        lines += [
            f"ip neigh replace {self.inner(peer)} lladdr {self.mac(peer)} dev {DEVICE} nud permanent"
            for peer in self.peers(node)
        ]
        return " && ".join(lines)

    def stitch(self, node: str, real: Mapping[str, str], cut: Collection[str] = ()) -> str:
        """Run in a guest whenever the outer addresses or the partitions change: points the node at where each peer
        is now, and makes it forget the peers it is cut from or that have no outer address."""
        lines = []
        for peer in self.peers(node):
            if peer in cut or peer not in real:
                lines.append(f"(bridge fdb del {self.mac(peer)} dev {DEVICE} self 2>/dev/null || true)")
            else:
                address = ipaddress.IPv4Address(real[peer])  # ValueError on anything else
                lines.append(f"bridge fdb replace {self.mac(peer)} dev {DEVICE} dst {address} self permanent")
        return " && ".join(lines)  # a peer that cannot be pointed at fails the stitch; nothing after it hides it
