import re,sys
T={1:"Forensics Fundamentals & Filesystem",2:"Registry & Cloud Storage Forensics",3:"Shell Items & Removable Device Profiling",4:"Email Forensics & Advanced Windows Artifacts",5:"Browser Forensics & KAPE Automation"}
CSS="""<style id="mf-topbar-css">
html{scroll-padding-top:64px}
body{padding-top:48px!important}
#mf-topbar{position:fixed;top:0;left:0;right:0;z-index:99999;height:48px;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 18px;direction:ltr;background:rgba(12,12,18,.88);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid rgba(111,150,245,.28);font-family:Roboto,'Segoe UI',system-ui,sans-serif;font-size:14px;box-sizing:border-box}
#mf-topbar *{box-sizing:border-box}
#mf-topbar a{border:0!important;color:#cfd6ee;text-decoration:none;padding:6px 11px;border-radius:9px;white-space:nowrap;transition:background .15s,color .15s;line-height:1.2}
#mf-topbar a:hover{background:rgba(124,58,237,.22);color:#fff}
#mf-topbar .mf-brand{font-weight:700;color:#8fb4ff;display:flex;align-items:center;gap:8px;padding-left:4px}
#mf-topbar .mf-brand i{display:inline-block;width:8px;height:8px;border-radius:50%;background:linear-gradient(135deg,#6fa8f5,#8b5cf6)}
#mf-topbar .mf-links,#mf-topbar .mf-pn{display:flex;align-items:center;gap:2px}
#mf-topbar .mf-cur{color:#a78bfa;font-weight:600;padding:6px 8px}
#mf-topbar .mf-dis{opacity:.35;pointer-events:none}
#mf-progress{position:fixed;top:48px;left:0;height:3px;width:0;z-index:99999;background:linear-gradient(90deg,#6fa8f5,#8b5cf6)}
#mf-foot{direction:ltr;max-width:860px;margin:0 auto;padding:0 22px 70px;display:flex;gap:14px;font-family:Roboto,'Segoe UI',system-ui,sans-serif}
#mf-foot a{border-bottom-width:1px!important;flex:1;display:block;padding:16px 18px;border-radius:14px;border:1px solid rgba(111,150,245,.28);background:rgba(23,23,34,.85);color:#cfd6ee;text-decoration:none;transition:border-color .15s,transform .15s}
#mf-foot a:hover{border-color:#8b5cf6;transform:translateY(-2px)}
#mf-foot small{display:block;color:#8a93b4;font-size:12px;margin-bottom:4px}
#mf-foot b{color:#a78bfa;font-size:15px}
#mf-foot .nx{text-align:right}
body>.page>.nav{display:none!important}
@media(max-width:640px){#mf-topbar .mf-cur{display:none}#mf-topbar{padding:0 8px;font-size:13px}#mf-topbar .mf-brand span,#mf-topbar .mf-hide{display:none}#mf-topbar a{padding:6px 8px}#mf-foot{flex-direction:column;padding:0 14px 50px}}
</style>"""
def build(n):
    p=f"chapter-{n-1}.html" if n>1 else None
    x=f"chapter-{n+1}.html" if n<5 else None
    pv=f'<a href="{p}" title="Chapter {n-1}">&larr; Ch {n-1}</a>' if p else '<a class="mf-dis">&larr;</a>'
    nx=f'<a href="{x}" title="Chapter {n+1}">Ch {x[8]} &rarr;</a>' if x else '<a class="mf-dis">&rarr;</a>'
    bar=f'<div id="mf-topbar"><div class="mf-links"><a class="mf-brand" href="/"><i></i><span>Mohamed Faried</span></a><a href="/">Home</a><a href="/courses/gcfe/">Course</a><a class="mf-hide" href="/archive/">Archive</a></div><div class="mf-pn">{pv}<span class="mf-cur">Chapter {n}</span>{nx}</div></div><div id="mf-progress"></div>'
    js="<script>(function(){var b=document.getElementById('mf-progress');function u(){var h=document.documentElement,s=h.scrollTop||document.body.scrollTop,m=(h.scrollHeight-h.clientHeight)||1;b.style.width=Math.min(100,s/m*100)+'%'}addEventListener('scroll',u,{passive:true});u()})()</script>"
    foot='<div id="mf-foot">'
    foot+=(f'<a href="{p}"><small>&larr; Previous</small><b>Chapter {n-1}</b><small style="margin:4px 0 0">{T[n-1]}</small></a>' if p else '<a href="/courses/gcfe/"><small>&larr; Back</small><b>All chapters</b></a>')
    foot+=(f'<a class="nx" href="{x}"><small>Next &rarr;</small><b>Chapter {n+1}</b><small style="margin:4px 0 0">{T[n+1]}</small></a>' if x else '<a class="nx" href="/courses/gcfe/"><small>Finished &check;</small><b>All chapters</b></a>')
    foot+='</div>'
    return bar,foot,js
for n in range(1,6):
    f=f"gcfe-notes/chapter-{n}.html"
    h=open(f,encoding="utf-8").read()
    if "mf-topbar" in h: continue
    bar,foot,js=build(n)
    h=h.replace("</head>",CSS+"</head>",1)
    h=re.sub(r"<body([^>]*)>",lambda m:"<body"+m.group(1)+">"+bar,h,1)
    i=h.rfind("</body>")
    h=h[:i]+foot+js+h[i:]
    open(f,"w",encoding="utf-8").write(h)
    print("patched",f)
