#!/usr/bin/env python3
"""Every address the site ever published must still return a page or a redirect. Reads git history and _redirects."""
import os,re,subprocess,fnmatch
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
o=subprocess.run(["git","-C",R,"log","--all","--name-only","--pretty=format:"],capture_output=True,text=True).stdout
old=sorted({x for x in o.split("\n") if x.endswith(".html") and not x.startswith(("_","docs/"))})
rules=[l.split() for l in open(R+"/_redirects") if l.strip() and l[0]=="/"]
def ok(u):
    f=R+u
    if os.path.isfile(f) or os.path.isfile(f+".html") or os.path.isfile(f.rstrip("/")+"/index.html"): return True
    return any(fnmatch.fnmatchcase(u,r[0]) or (r[0].endswith("/*") and u.rstrip("/")==r[0][:-2]) for r in rules if not r[-1].startswith("404"))
U={v for x in old for v in ("/"+x,"/"+re.sub(r"(index)?\.html$","",x))}
bad=sorted(u for u in U if not ok(u))
print(len(old),"old pages,",len(U),"addresses checked,",len(bad),"would 404"); [print("404",b) for b in bad]
