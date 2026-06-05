# Somesh

Sovereign mesh coordination utility for the Influwealth infrastructure layer.

## Role
Somesh provides coordination and consensus primitives for the Sovereign Mesh:
- Mesh node discovery and registration
- Distributed consensus for capsule scheduling
- Cross-node state synchronization
- Mesh topology visualization

## Relationship to Sovereign Mesh
Somesh is the coordination layer; `sovereign-mesh` is the capsule runtime.
Together they form the complete sovereign execution fabric.

## SAP Node ID: `somesh`

## Port: 7798

## Tech Stack
- Python
- gRPC (node-to-node communication)
- Raft consensus (distributed coordination)

## Development
```bash
pip install -r requirements.txt
python coordinator.py
```
