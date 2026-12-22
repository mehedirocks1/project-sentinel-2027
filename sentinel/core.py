from .modules import MODULES
SEV={"critical":25,"high":15,"medium":8,"low":3}
def audit(answers=None):
    answers=answers or {}
    findings=[]; modules=[]
    total_w=sum(m["weight"] for m in MODULES); earned=0; verified=0; total_checks=0
    for m in MODULES:
        pts=0; maxpts=0
        for c in m["checks"]:
            total_checks+=1; w=SEV[c["severity"]]; maxpts+=w
            v=answers.get(f"{m['id']}.{c['key']}", answers.get(c["key"],"not_verified"))
            if v in ("pass","yes",True): pts+=w; verified+=1; status="PASS"
            elif v in ("partial","warning"): pts+=w//2; verified+=1; status="WARNING"
            elif v in ("na","not_applicable"): pts+=w; status="NOT APPLICABLE"
            elif v in ("fail","no",False): status="FAIL"; verified+=1
            else: status="NOT VERIFIED"
            if status in ("FAIL","WARNING","NOT VERIFIED"):
                findings.append({"module":m["id"],"module_name":m["name"],"check":c["label"],"severity":c["severity"],"status":status,"fix":c["fix"]})
        score=round(100*pts/maxpts) if maxpts else 100
        earned+=m["weight"]*score/100
        modules.append({"id":m["id"],"name":m["name"],"weight":m["weight"],"score":score})
    overall=round(100*earned/total_w)
    rating="Excellent" if overall>=95 else "Strong" if overall>=85 else "Moderate" if overall>=70 else "High Risk" if overall>=50 else "Critical"
    findings.sort(key=lambda x:-SEV[x["severity"]])
    return {"overall_score":overall,"rating":rating,"audit_coverage":round(100*verified/total_checks),"modules":modules,"findings":findings,
            "critical_findings":sum(1 for f in findings if f["severity"]=="critical" and f["status"]=="FAIL"),
            "remediation_roadmap":{"7_days":[f["fix"] for f in findings if f["severity"]=="critical"][:10],
                                   "30_days":[f["fix"] for f in findings if f["severity"]=="high"][:10],
                                   "90_days":[f["fix"] for f in findings if f["severity"] in ("medium","low")][:10]}}
DEMO={f"{m['id']}.{c['key']}":("pass" if i%3 else "fail") for m in MODULES for i,c in enumerate(m["checks"])}
