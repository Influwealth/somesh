"""
Somesh — Sovereign Mesh Coordinator
Sovereign Agent Protocol node: somesh
Port: 7798

Provides distributed coordination for the Sovereign Mesh runtime.
"""
from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class NodeRole(str, Enum):
    LEADER = "leader"
    FOLLOWER = "follower"
    CANDIDATE = "candidate"


@dataclass
class MeshPeer:
    peer_id: str
    address: str
    port: int
    role: NodeRole = NodeRole.FOLLOWER
    online: bool = True
    last_heartbeat: float = 0.0


class SomeshCoordinator:
    """Distributed coordinator for Sovereign Mesh nodes. Consensus is mocked."""

    def __init__(self, node_id: str = "somesh-primary") -> None:
        self.node_id = node_id
        self.role = NodeRole.FOLLOWER
        self.peers: dict[str, MeshPeer] = {}
        self.term: int = 0

    def register_peer(self, peer_id: str, address: str, port: int) -> MeshPeer:
        peer = MeshPeer(peer_id=peer_id, address=address, port=port)
        self.peers[peer_id] = peer
        return peer

    def elect_leader(self) -> str:
        """Simple leader election — returns the peer with lexicographically smallest ID."""
        all_nodes = list(self.peers.keys()) + [self.node_id]
        leader_id = min(all_nodes)
        self.role = NodeRole.LEADER if leader_id == self.node_id else NodeRole.FOLLOWER
        self.term += 1
        return leader_id

    def topology(self) -> dict[str, Any]:
        return {
            "node_id": self.node_id,
            "role": self.role,
            "term": self.term,
            "peers": {pid: {"address": p.address, "port": p.port, "online": p.online} for pid, p in self.peers.items()},
        }


if __name__ == "__main__":
    coord = SomeshCoordinator("somesh-primary")
    coord.register_peer("sovereign-mesh-node-1", "localhost", 7800)
    leader = coord.elect_leader()
    print(f"Leader: {leader}")
    print(f"Topology: {coord.topology()}")
