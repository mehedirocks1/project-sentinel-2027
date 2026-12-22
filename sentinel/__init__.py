"""Project Sentinel 2027.

Layout:
- ``sentinel/modules/`` — one file per module (28 modules), declarations only
- ``sentinel/core/``    — audit/scoring engine, separate from modules
- ``sentinel/server.py``— web dashboard
- ``legacy/``           — local-network-auditor v4.1 engine, preserved as-is
"""
__version__ = "0.2.0"
