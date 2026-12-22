import sys; sys.path.insert(0,'.')
from sentinel.modules import MODULES
from sentinel.core import audit,DEMO
from sentinel.analyst import ask
def test_28(): assert len(MODULES)==28
def test_score(): r=audit(DEMO); assert 0<=r["overall_score"]<=100 and r["findings"]
def test_unverified_not_safe(): r=audit({}); assert r["audit_coverage"]==0 and r["overall_score"]==0
def test_analyst_bn(): assert "স্কোর" in ask("CCTV নিরাপদ করতে কী করব?",audit(DEMO))
def test_roadmap(): assert audit(DEMO)["remediation_roadmap"]["7_days"]
