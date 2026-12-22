"""Structure guard: one file per module, core separate, legacy preserved."""
import importlib
import os
import sys

sys.path.insert(0, ".")
from sentinel.modules import MODULES, MODULE_DEFS, get_module

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_28_modules_each_in_own_file():
    files = [f for f in os.listdir(os.path.join(ROOT, "sentinel", "modules"))
             if f.endswith(".py") and f not in ("__init__.py", "base.py")]
    assert len(files) == 28, files
    assert len(MODULE_DEFS) == 28 and len(MODULES) == 28


def test_each_module_file_exposes_matching_MODULE():
    for defn in MODULE_DEFS:
        fname = defn.id.replace("-", "_")
        if defn.id == "server":
            fname = "server_infrastructure"
        mod = importlib.import_module(f"sentinel.modules.{fname}")
        assert mod.MODULE.id == defn.id
        assert get_module(defn.id) is defn


def test_no_single_file_modules_or_core():
    assert not os.path.exists(os.path.join(ROOT, "sentinel", "modules.py"))
    assert not os.path.exists(os.path.join(ROOT, "sentinel", "core.py"))
    assert os.path.isfile(os.path.join(ROOT, "sentinel", "core", "audit.py"))


def test_legacy_auditor_preserved():
    legacy = os.path.join(ROOT, "legacy", "local_network_auditor.py")
    assert os.path.isfile(legacy) and os.path.getsize(legacy) > 50000
