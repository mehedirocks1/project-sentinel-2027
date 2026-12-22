# Architecture
Layers: Router integration (MikroTik API/REST/NetFlow) | Network sensor (flow metadata) | Endpoint agent/agentless | Device API (CCTV/switch/server).

## Code structure
- `sentinel/modules/*.py` — one file per module (28 modules). Each file only
  declares its checks (`MODULE = ModuleDef(...)`); editing one module never
  touches another. `base.py` holds the shared `Check`/`ModuleDef` types and
  `__init__.py` is the explicit registry.
- `sentinel/core/` — the audit engine (scoring, findings, roadmap), kept
  separate from module definitions so rules change in one place.
- `sentinel/server.py` — stdlib web dashboard; `sentinel.py` — CLI.
- `legacy/local_network_auditor.py` — v4.1 engine preserved unchanged;
  Sentinel modules will absorb/wrap it piece by piece.

Base: Python stdlib web+CLI. Target stack: React/Next, FastAPI, Go collector, PostgreSQL, ClickHouse, OpenSearch, Redis, Zeek, Suricata, Wazuh/osquery, Keycloak, Docker.
