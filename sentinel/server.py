import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from .core import audit,DEMO
from .modules import MODULES
from .analyst import ask
HTML="""<!doctype html><title>Project Sentinel 2027</title><body style='font-family:system-ui;background:#07111f;color:#e8f1ff;margin:0;padding:24px'>
<h1>🛡️ Project Sentinel 2027</h1><p>Enterprise Cyber Security Intelligence & Defence Platform — authorized audit only, metadata never content.</p>
<div id=s></div><h2>28 Modules</h2><div id=m></div><h2>AI Analyst</h2>
<input id=q size=60 placeholder='CCTV নিরাপদ করতে কী করব? / ransomware risk?'><button onclick=ask()>Ask</button><pre id=a></pre>
<script>
fetch('/api/audit?demo=1').then(r=>r.json()).then(d=>{s.innerHTML=`<h2>Score ${d.overall_score}/100 ${d.rating} · Coverage ${d.audit_coverage}% · Critical ${d.critical_findings}</h2>`;
m.innerHTML=d.modules.map(x=>`<div>${x.name}: <b>${x.score}%</b></div>`).join('')});
function ask(){fetch('/api/ask?q='+encodeURIComponent(q.value)).then(r=>r.text()).then(t=>a.textContent=t)}
</script>"""
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        from urllib.parse import urlparse,parse_qs
        u=urlparse(self.path); q=parse_qs(u.query)
        if u.path=="/api/modules": body=json.dumps(MODULES).encode(); ct="application/json"
        elif u.path=="/api/audit": body=json.dumps(audit(DEMO)).encode(); ct="application/json"
        elif u.path=="/api/ask": body=ask(q.get("q",[""])[0],audit(DEMO)).encode(); ct="text/plain; charset=utf-8"
        else: body=HTML.encode(); ct="text/html; charset=utf-8"
        self.send_response(200); self.send_header("Content-Type",ct); self.end_headers(); self.wfile.write(body)
def serve(port=8770): print(f"Sentinel http://127.0.0.1:{port}/"); HTTPServer(("127.0.0.1",port),H).serve_forever()
