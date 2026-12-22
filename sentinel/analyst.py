def ask(q,result):
    ql=q.lower(); f=result["findings"]
    if any(w in ql for w in ["cctv","ক্যামেরা"]): sel=[x for x in f if x["module"]=="cctv"]
    elif any(w in ql for w in ["ransomware","র‍্যানসম"]): sel=[x for x in f if x["module"] in ("worm-ransomware","backup-dr","readiness")]
    elif any(w in ql for w in ["whatsapp","হোয়াটসঅ্যাপ"]): sel=[x for x in f if x["module"]=="app-activity"]
    elif any(w in ql for w in ["mikrotik","router","রাউটার"]): sel=[x for x in f if x["module"]=="mikrotik-auditor"]
    else: sel=f[:5]
    bn=any("\u0980"<=ch<="\u09ff" for ch in q)
    if bn:
        lines=[f"সামগ্রিক স্কোর {result['overall_score']}/100 ({result['rating']}), audit coverage {result['audit_coverage']}%।"]
        lines+=[f"- {x['module_name']}: {x['check']} [{x['status']}] → {x['fix']}" for x in sel[:5]] or ["- এই বিষয়ে কোনো finding নেই।"]
    else:
        lines=[f"Overall score {result['overall_score']}/100 ({result['rating']}), audit coverage {result['audit_coverage']}%."]
        lines+=[f"- {x['module_name']}: {x['check']} [{x['status']}] -> {x['fix']}" for x in sel[:5]] or ["- No findings on this topic."]
    return "\n".join(lines)
