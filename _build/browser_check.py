"""Opens every page at six widths (needs: python3 -m http.server 8099, and npm i axe-core in /tmp/x)."""
import asyncio,glob,os,json
from playwright.async_api import async_playwright
R="/home/claude/dominionlocalbusinessdirectory-site"
P=sorted("/"+os.path.relpath(p,R).replace("index.html","") for p in glob.glob(R+"/**/*.html",recursive=True) if "/_build/" not in p and "/docs/" not in p and "google7f" not in p)
axe=open("/tmp/x/node_modules/axe-core/axe.min.js").read()
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); n=0;bad=[];seen={}
        for w in (2560,1920,1440,1024,768,390):
            cx=await b.new_context(viewport={"width":w,"height":900},reduced_motion="reduce")
            await cx.route("**/*",lambda r:r.continue_() if "localhost" in r.request.url else r.abort())
            pg=await cx.new_page(); errs=[]
            pg.on("pageerror",lambda e:errs.append(str(e)))
            pg.on("response",lambda r:errs.append(f"{r.status} {r.url}") if r.status>=400 else None)
            for u in P:
                errs.clear(); await pg.goto("http://localhost:8099"+u); n+=1
                await pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}scrollTo(0,0)}")
                x=await pg.evaluate("""()=>{let h=document.querySelector('h1').getBoundingClientRect(),l=document.querySelector('.logo img').getBoundingClientRect();return {sw:document.documentElement.scrollWidth-innerWidth,h:h.left-l.left,br:[...document.images].filter(i=>i.getAttribute('src')&&i.complete&&!i.naturalWidth).map(i=>i.src),c:document.querySelector('.crumb')?getComputedStyle(document.querySelector('.crumb')).display:'-',b:[...document.querySelectorAll('.hero .btn')].slice(0,1).map(x=>x.getBoundingClientRect().bottom)[0]}""" + "}")
                if x["sw"]>0 or abs(x["h"])>2 or x["br"] or x["c"]=="none" or errs or (x["b"] and x["b"]>900): bad.append((w,u,x,errs[:3]))
                if w in(1440,390):
                    await pg.evaluate(axe); r=await pg.evaluate("()=>axe.run(document,{runOnly:['wcag2a','wcag2aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].html.slice(0,140),v.nodes[0].failureSummary.slice(0,200)]))")
                    for v in r: seen.setdefault(v[0],[]).append((w,u,v))
            await cx.close()
        print(n,"page loads,",len(bad),"with layout or loading problems"); [print(x) for x in bad[:15]]
        for k,v in seen.items(): print("AXE",k,len(v),"pages; e.g.",v[0])
        await b.close()
asyncio.run(m())
