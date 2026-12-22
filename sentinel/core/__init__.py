"""Sentinel core: audit engine, kept separate from module definitions."""
from .audit import DEMO, SEV, SEVERITY_WEIGHTS, audit

__all__ = ["audit", "DEMO", "SEV", "SEVERITY_WEIGHTS"]
