# Project Sentinel 2027
Web-based Enterprise Cyber Security Auditing, Monitoring & Defence Platform (base v0.1).
28 modules: command centre, assets, app activity (metadata only), MikroTik, CCTV, worm/ransomware, endpoint, VLAN, firewall, WiFi, identity, DLP, AI/shadow IT, server, OT, SIEM, AI analyst (Bangla/English), readiness, incident response, backup/DR, protocols, compliance, defence edition, architecture, stack, scoring, reports, roadmap.
Legacy engine: `legacy/local_network_auditor.py` = local-network-auditor v4.1 (subnet scan, MikroTik API/REST, NetFlow, WhatsApp pattern, hop/worm, PDF report) — all previous features kept.
Run: `python sentinel.py serve` -> http://127.0.0.1:8770/ | `python sentinel.py demo` | `python sentinel.py ask "ransomware risk?"`
Principles: authorized only, metadata never content, credentials memory-only, NOT VERIFIED never counted safe.
