"""Backwards-compatible shim; logic lives in modules/ai_analyst.py."""
from .modules.ai_analyst import ask

__all__ = ["ask"]
