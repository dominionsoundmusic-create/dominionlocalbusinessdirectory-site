#!/usr/bin/env python3
"""Playbook checks for every built page. Run after build.py: python3 _build/check.py
Prints errors and warnings, then the overlap between community pages."""
import os,re,json,sys,glob,html,itertools
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S="https://dominionlocalbusinessdirectory.com"
pages=sorted(p for p in glob.glob(R+"/**/*.html",recursive=True) if "/_build/" not in p and "/docs/" not in p and "google7f" not in p)
E=[];W=[];T={};D={};TXT={}
rel=lambda p:os.path.relpath(p,R)
def exists(u):
    u=u.split("#")[0].split("?")[0]
    if u in("","/"): return True
    f=R+u
    return os.path.isfile(f) or os.path.isfile(f.rstrip("/")+"/index.html")
BAN=["your trusted partner","one-stop","look no further","unmatched","we've got you covered","cutting-edge","elevate your","digital age","lorem","todo","tbd","placeholder text","guarantee","testimonial","#1 "]
for p in pages:
    s=open(p).read(); r=rel(p); no="noindex" in s
    main=s[s.index("<main"):s.index("</main>")]
    vis=html.unescape(re.sub(r"<[^>]+>"," ",re.sub(r"<(script|style).*?</\1>","",main,flags=re.S))); vis=re.sub(r"\s+"," ",vis)
    TXT[r]=vis
    t=html.unescape(re.search(r"<title>(.*?)</title>",s).group(1)); d=html.unescape(re.search(r'name="description" content="(.*?)"',s).group(1))
    if (re.search(r"-tx/index.html$",r) or r.split("/")[0] in ("texas","florida","arizona","georgia","utah","north-carolina","south-carolina","hawaii") or "Own a business in" in main and r.count("/")==1) and "Want more than a listing?" not in main: E.append(f"{r}: premium offer missing")
    if t in T: E.append(f"{r}: same title as {T[t]}")
    if d in D: E.append(f"{r}: same description as {D[d]}")
    T[t]=r; D[d]=r
    if len(t)>62: E.append(f"{r}: title {len(t)}")
    if not no and not 70<=len(d)<=160: W.append(f"{r}: description {len(d)}")
    if len(re.findall("<h1",s))!=1: E.append(f"{r}: H1 count")
    lv=[int(x) for x in re.findall(r"<h([1-6])",main)]
    for a,b in zip(lv,lv[1:]):
        if b>a+1: E.append(f"{r}: heading jumps h{a} to h{b}"); break
    ids=re.findall(r'\bid="([^"]+)"',s)
    for i in set(ids):
        if ids.count(i)>1: E.append(f"{r}: id {i} used twice")
    if not no and f'rel="canonical" href="{S}/' not in s: E.append(f"{r}: canonical")
    for im in re.findall(r"<img[^>]*>",main):
        if 'src="' not in im: continue
        for a in ('alt="','width="','height="'):
            if a not in im: E.append(f"{r}: image missing {a} {im[:80]}")
        if not exists(re.search(r'src="([^"]+)"',im).group(1)): E.append(f"{r}: missing file {im[:90]}")
    srcs=re.findall(r'<img src="(/images/[^"]+)"',main)
    for u in set(srcs):
        if srcs.count(u)>1: W.append(f"{r}: photo used {srcs.count(u)} times: {u}")
    if not no and len(set(srcs))<3: W.append(f"{r}: {len(set(srcs))} photos (hero plus two wanted)")
    for u in re.findall(r'srcset="([^"]+)"',s):
        for x in u.split(", "):
            if not exists(x.split()[0]): E.append(f"{r}: srcset file {x}")
    for u in re.findall(r'(?:href|src)="(/[^"]*)"',s):
        if not exists(u): E.append(f"{r}: broken link {u}")
        if "#" in u:
            q,h=u.split("#",1); q=q.split("?")[0]; f=R+(q if q.endswith(".html") else q.rstrip("/")+"/index.html")
            if h and f'id="{h}"' not in open(f).read(): E.append(f"{r}: no anchor {u}")
    lds=[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)]
    nodes=[n for x in lds for n in x.get("@graph",[x])]; ty=[n["@type"] for n in nodes]
    if not no:
        for want in ("Organization","WebPage"):
            if want not in ty: E.append(f"{r}: schema has no {want}")
        if r!="index.html" and "BreadcrumbList" not in ty: E.append(f"{r}: schema has no BreadcrumbList")
        if len(lds)!=1: W.append(f"{r}: {len(lds)} schema blocks (one graph wanted)")
        if "dateModified" not in s: E.append(f"{r}: no modified date")
    vq=[html.unescape(x) for x in re.findall(r"<summary>(.*?)</summary>",main)]
    sq=[q["name"] for n in nodes if n["@type"]=="FAQPage" for q in n["mainEntity"]]
    if vq!=sq: E.append(f"{r}: FAQ schema does not match the page")
    if vq and not 3<=len(vq)<=6: W.append(f"{r}: {len(vq)} questions")
    for b in BAN:
        if b in vis.lower(): E.append(f"{r}: banned words: {b}")
    if re.search("[\u2013\u2014]",vis): E.append(f"{r}: dash in copy")
    if 'class="crumb"' not in s and r not in("index.html","404.html","thanks/index.html"): E.append(f"{r}: no breadcrumbs")
    if 'id="listen"' not in s or 'data-lang="es"' not in s: E.append(f"{r}: listen or translate button missing")
sm=re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>",open(R+"/sitemap.xml").read())
want={S+"/"+rel(p).replace("index.html","") for p in pages if "noindex" not in open(p).read()}
if {u for u,_ in sm}!=want: E.append("sitemap does not match the pages: "+str({u for u,_ in sm}^want))
for u,d in sm:
    f=R+u[len(S):]; f=f if f.endswith(".html") else f.rstrip("/")+"/index.html"
    if f'"dateModified":"{d}"' not in open(f).read().replace('": "','":"'): E.append(f"{u}: sitemap date and page date differ")
if not os.path.exists(R+"/llms.txt"): E.append("llms.txt missing")
forms={"claim.html":"free-listing","featured/index.html":"featured-page","listing/dominion-tee-co/index.html":"listing-message","listing/dominion-book-co/index.html":"listing-message"}
for f,n in forms.items():
    s=open(R+"/"+f).read()
    if f'<form name="{n}"' not in s and f'name="{n}" method="POST"' not in s: E.append(f"{f}: form {n} missing")
    for x in ('data-netlify="true"',f'name="form-name" value="{n}"'): 
        if x not in s: E.append(f"{f}: form {n} lacks {x}")
def sh(t): w=re.findall(r"[a-z0-9']+",t.lower()); return {tuple(w[i:i+5]) for i in range(len(w)-4)}
tw={r:sh(x) for r,x in TXT.items() if re.match(r"[a-z-]+-tx/|listing/.+/(.+-near-|windshield-replacement-)",r)}
ov=sorted(((len(a&b)/len(a|b),x,y) for (x,a),(y,b) in itertools.combinations(tw.items(),2)),reverse=True)
if ov[0][0]>=.15: E.append(f"community pages overlap {ov[0][0]:.1%}: {ov[0][1]} and {ov[0][2]}")
print(len(pages),"pages,",len(E),"errors,",len(W),"warnings")
for x in E: print("ERROR",x)
for x in W: print("warn ",x)
print("overlap, community pages: highest %.1f%% (%s, %s), lowest %.1f%%"%(ov[0][0]*100,ov[0][1],ov[0][2],ov[-1][0]*100))
print("words, community pages:",min(len(TXT[r].split()) for r in tw),"to",max(len(TXT[r].split()) for r in tw))
sys.exit(bool(E))
