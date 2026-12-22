# Project Sentinel 2027
Web-based Enterprise Cyber Security Auditing, Monitoring & Defence Platform (base v0.2).

28 modules: command centre, assets, app activity (metadata only), MikroTik, CCTV, worm/ransomware, endpoint, VLAN, firewall, WiFi, identity, DLP, AI/shadow IT, server, OT, SIEM, AI analyst (Bangla/English), readiness, incident response, backup/DR, protocols, compliance, defence edition, architecture, stack, scoring, reports, roadmap.

## Code layout (one file per module)
```
sentinel/
  modules/            # one file per module — edit a module in its own file
    base.py           #   shared Check / ModuleDef types
    __init__.py       #   registry (MODULE_DEFS / MODULES / get_module)
    command_centre.py
    asset_intelligence.py
    app_activity.py
    mikrotik_auditor.py
    cctv.py  worm_ransomware.py  endpoint.py  vlan.py  firewall.py
    wifi.py  identity.py  dlp.py  ai_shadow_it.py
    server_infrastructure.py  ot.py  siem.py  ai_analyst.py
    readiness.py  incident_response.py  backup_dr.py
    protocol_compliance.py  compliance.py  defence_edition.py
    architecture.py  tech_stack.py  scoring.py  reports.py  roadmap.py
  core/               # audit engine, separate from module definitions
    audit.py          #   scoring, findings, 7/30/90 roadmap, DEMO answers
  server.py           # web dashboard
  analyst.py          # shim -> modules/ai_analyst.py
legacy/
  local_network_auditor.py   # local-network-auditor v4.1, preserved as-is
tests/
sentinel.py           # CLI entry point
```

To add a module: create `sentinel/modules/<name>.py` exposing `MODULE`
(see `sentinel/modules/base.py`), then add one import + one line in
`sentinel/modules/__init__.py`. Scoring rules live only in `sentinel/core/`.

Legacy engine: `legacy/local_network_auditor.py` = local-network-auditor v4.1 (subnet scan, MikroTik API/REST, NetFlow, WhatsApp pattern, hop/worm, PDF report) — all previous features kept.

Run: `python sentinel.py serve` -> http://127.0.0.1:8770/ | `python sentinel.py demo` | `python sentinel.py ask "ransomware risk?"`

Principles: authorized only, metadata never content, credentials memory-only, NOT VERIFIED never counted safe.
