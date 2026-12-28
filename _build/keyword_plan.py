#!/usr/bin/env python3
"""Turns keywords/raw-*.tsv into the spreadsheet and docs/keyword-plan.md. Stops if any keyword with 10+ searches has no page and no reason."""
import re,os,sys,collections,datetime
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
sys.dont_write_bytecode=True
B=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(B); sys.path.insert(0,B)
from listings import LISTINGS,TOWNS
raw=[r.rstrip("\n").split("\t") for r in open(R+"/keywords/raw-2026-12-27.tsv")]
num=lambda x:None if x=="" else float(x)
rows=[dict(kw=r[0],type="Question" if r[1]=="Q" else "Suggestion",vol=int(float(r[2] or 0)),kd=None if r[3]=="" else int(float(r[3])),cpc=num(r[4]),seed=r[5],note=r[7]) for r in raw]
TN=sorted(TOWNS.values(),key=len,reverse=True)
def town(k):
    for t in TN:
        if t.lower() in k: return t
sl=lambda t:t.lower().replace(" ","-")
TRADES=[("Places to eat","restaurants",("restaurants","bbq","breakfast","mexican restaurant","coffee shop","catering"),("Restaurant",)),("Florists","florists",("florist","flower shop","flower delivery"),("Florist",)),("Auto repair and tires","auto-repair",("auto repair","mechanic","tire shop","body shop"),("Auto Repair",)),("Plumbers","plumbers",("plumber",),("Plumbing","Heating, Air and Plumbing")),("Heating and air","heating-and-air",("ac repair","hvac"),("Heating, Air and Plumbing",)),("Bakeries","bakeries",("bakery",),("Bakery",))]
US="new york|nyc|ny|california|ca|florida|fl|new jersey|nj|ohio|georgia|ga|massachusetts|ma|michigan|mi|colorado|washington|wa|illinois|il|north carolina|nc|pennsylvania|pa|utah|maryland|md|new hampshire|nh|arizona|az|virginia|va|connecticut|ct|rhode island|oregon|tennessee|tn|missouri|mo|minnesota|mn|maine|alabama|delaware|idaho|wisconsin|hawaii|oklahoma|ok|nevada|nv|louisiana|indiana|kentucky|ky|iowa|kansas|nebraska|tulsa|brooklyn|los angeles|san diego|chicago|sacramento|san francisco|seattle|portland|las vegas|vegas|miami|orlando|tampa|jacksonville|boston|denver|phoenix|boise|atlanta|philadelphia|pittsburgh|st louis|memphis|detroit|minneapolis|baltimore|albuquerque|long island|orange county|lancaster|broward|south florida|nys|new orleans|cleveland|columbus|cincinnati|milwaukee|charlotte|raleigh|asheville|knoxville|nashville|louisville|omaha|honolulu"
BIGTX=("houston","dallas","austin","san antonio","el paso","plano","allen","mckinney","richardson","san marcos","fort worth","frisco")
OLD="existing"; W1="wave 1"; W2="wave 2"; W3="wave 3"; W4="wave 4"
def place(r):
    k=r["kw"]; h=lambda p:re.search(p,k)
    if r["seed"]=="Texas towns":
        t=town(k)
        for n,s,ks,_ in TRADES:
            if any(re.match(rf"{x} {t.lower()}",k) for x in ks): return W3,f"/{sl(t)}-tx/{s}/"
        if h(r"^businesses|^small businesses|^business directory|^shops in"): return OLD,f"/{sl(t)}-tx/"
        if h("chamber of commerce"): return "unused","People want the chamber's own site. The community page links to it"
        if h("things to do"): return "unused","Travel search. A business list does not answer it"
        return "unused","Trade not listed here yet. Gets a page when we have five checked businesses"
    if h(r"costco|holly hill|appletree|canyon park|utica business park|willis tower|empire state|business depot|omni centre|payal|englewood business|business center|business park|z88|vcu|98five"): return "unused","One building, store or company"
    if h(r"wordpress|\bwp\b|plugin|theme|template|script|software|\bapp\b|wix|php|divi|excel|submission software|build (a|an)|create|make a|make money|start (a|an|local)|business model|set ?up active|active directory|seo|sign$|website 10|directory business for sale|web directory|download|database|email|mailing|how to (make|build|start)|categories|terms and conditions|interactive"): return "unused","People who want to build a directory or buy data, not use one"
    if h(r"\bdba\b|llc|ein\b|secretary of state|license|credit|loan|grant|tax|deduct|expenses|job|startup|marketing guide|guide|name search|name directory|who owns|ownership|address search|price list|will online|spam|business card|gift|advertising|directory staff|staff directory|franchise|broker|business list for sale|owners list|owner directory|owners directory|company directory|types list|mentor|manager directory|partner directory|trade partners|phone numbers? directory|telephone|phone book|phone directory|business phone|reverse|look ?up"): return "unused","Paperwork, money, jobs or phone look-up. Not what this site does"
    if h(r"for sale"): return "unused","Selling a business. The page would mislead people"
    if h(r"black|african american|minority"): return W4,"/black-owned-businesses/"
    if h(r"christian|shepherd"): return W4,"/christian-businesses/"
    if h(r"veteran|women|woman"): return "unused","Wait until owners tell us this about themselves and ask to be grouped"
    if h(r"jewish|filipino|armenia|catholic|muslim|islamic|iran|israel|latino|vietnam|chinese|amish|native hawaiian|gay|lgbt|cannabis|ai business|music business|gaming|dog business|alumni|green|indian"): return "unused","A special group this list does not serve yet"
    if h(r"google"): 
        return (W1,"/guides/list-your-business-on-google/") if h(r"list|listing") and not h("category|optimi") else ("unused","People want Google itself")
    if h(r"apple maps|\bbing\b|yahoo"): return (W1,"/guides/list-your-business-on-apple-maps-bing-and-yahoo/") if h("list") else ("unused","People want that company itself")
    if h(r"^(what|how) .*(d&b|cylex|manta)"): return "unused","People want that company itself"
    if h(r"yelp|trip ?advisor|angie|411|mapquest|foursquare|citysearch|citysquares|manta|yellow ?pages?|\byp\b|yasabe|hotfrog") and h(r"list|free"): return W1,"/guides/free-business-listing-sites/"
    if h(r"what (is|are)|examples|meaning|local business list$"): return W1,"/guides/what-is-a-business-directory/"
    if h(r"dun|d&b|\bdnb\b|d u n s|better business|\bbbb\b|manta|yellow|white pages|cylex|navmii|brownbook|alexa|linkedin|nextdoor|meta |facebook|whatsapp|foursquare|apollo|enigma|maremoto|amfibi|iglobal|yalwa|hotfrog|small business administration|\bsba\b|sdo |8a |fdot|mdot|superpages|mailchimp|thomson|listplace|verizon|staples|websters|who's who|canpages|411|express business|connection business|small business association|bright local|pure local|true local|hoover|azure|truelocal"): return "unused","People want that company or office itself"
    if h(r"\buk\b|united kingdom|brit|england|australia|\baus\b|sydney|melbourne|perth|adelaide|canad|toronto|ontario|calgary|alberta|victoria bc|ottawa|new zealand|\bnz\b|india|mumbai|pune|chennai|hyderabad|ahmedabad|jaipur|bhopal|nagpur|pakistan|islamabad|singapore|\bsg\b|sgp|malaysia|philippin|\bph\b|iloilo|hong kong|china|dubai|abu dhabi|emirates|\buae\b|saudi|kuwait|middle east|iraq|istanbul|africa|cape town|durban|pretoria|mossel|nigeria|kenya|botswana|congo|\bsa online|ireland|dublin|london|surrey|guildford|enfield|hampshire business|dorset|docklands|isle of man|netherlands|sri lanka|nepal|dominica|fredericton|yorkton|candle lake|canmore|sunshine coast|canberra|north bay|global|world"): return "unused","Outside the United States"
    for c in BIGTX:
        if re.search(rf"\b{c}\b",k): return W2,f"/{c.replace(' ','-')}-tx/"
    if town(k): return OLD,f"/{sl(town(k))}-tx/"
    if h("texas"): return OLD,"/texas/"
    if re.search(rf"\b({US})\b",k): return "later","Another state. Texas is first"
    if h(r"free|list (my|your)|(put|get|add).*business|places to list|where.*list|sites|websites|submission|listing 4 free|how do i list|how to list|how can i list|add$"):
        return (W1,"/guides/free-business-listing-sites/") if h(r"sites?\b|websites?|top |best|where|places|worldwide|submission|how") else (OLD,"/claim.html")
    if h(r"service|management|optimization"): return OLD,"/featured/"
    if h(r"near me|local business|usa|\bus\b|america|united states|national|online|small business (directory|list)|business director|business listing|directory list|my business list|list my business|public|state business|find local|directory$|connection|owner|american|where to|apple business|yelp"): 
        return ("later","A single town outside Texas") if re.match(r"^(?!.*(local|online|small|usa|\bus\b|america|united|national|best|top|public|state|new|free|general|my|your)\b)[a-z' ]+ business directory( 2026)?$",k) and k not in("business directory","american business directory","apple business directory","yelp business directory","where to business directory") else (OLD,"/")
    if h(r"in my area"): return OLD,"/"
    if h(r"lotto|baba ijebu|locations direct|contact list|essentials|ideas|names list|machines|products list|supplies|saturday|vendor|drama|certificate|how many|how to run"): return "unused","Not about finding or listing a local business"
    return None,None
bad=[]; best={}
for r in rows:
    if r["vol"]>=10 and not r["note"]:
        r["st"],r["pg"]=place(r)
        if r["st"] is None: bad.append(r["kw"])
    elif r["note"]: r["st"],r["pg"]="repeat",r["note"]
    else: r["st"],r["pg"]="under 10",""
if bad: print(len(bad),"not classified:",bad[:80]); sys.exit(1)
# ---- spreadsheet
wb=Workbook(); wb.remove(wb.active); F="Arial"
def tab(name,cols,data,widths):
    ws=wb.create_sheet(name[:31]); ws.append(cols)
    for d in data: ws.append(d)
    for c in ws[1]: c.font=Font(name=F,bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="0F1E35"); c.alignment=Alignment(vertical="center")
    for i,w in enumerate(widths): ws.column_dimensions[get_column_letter(i+1)].width=w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font=Font(name=F,size=11)
            if cols[c.column-1]=="CPC": c.number_format="$#,##0.00"
            if cols[c.column-1]=="Volume": c.number_format="#,##0"
    ws.freeze_panes="B2"; ws.auto_filter.ref=ws.dimensions
C=["Keyword","Type","Volume","SEO Difficulty","CPC","Seed","Note"]; WD=[52,13,11,16,10,32,52]
seeds=list(dict.fromkeys(r["seed"] for r in rows))
allr={}
for r in rows:
    o=allr.get(r["kw"])
    if not o: allr[r["kw"]]=dict(r,seeds=[r["seed"]])
    else:
        o["seeds"].append(r["seed"]) if r["seed"] not in o["seeds"] else None
        if o["note"] and not r["note"]: o.update(note="",st=r["st"],pg=r["pg"])
key=lambda r:(-r["vol"],999 if r["kd"] is None else r["kd"],r["kw"])
AL=sorted(allr.values(),key=key)
tab("ALL",C+["Plan"],[[r["kw"],r["type"],r["vol"],r["kd"],r["cpc"],"; ".join(r["seeds"]),r["note"],"" if r["st"] in("repeat","under 10") else (r["pg"] if r["st"] in(OLD,W1,W2,W3,W4) else f"{'Later' if r['st']=='later' else 'Not used'}: {r['pg']}")] for r in AL],WD+[62])
for s in seeds:
    L=[r for r in rows if r["seed"]==s]
    tab(s,C,[[r["kw"],r["type"],r["vol"],r["kd"],r["cpc"],r["seed"],r["note"]] for ty in("Suggestion","Question") for r in sorted((x for x in L if x["type"]==ty),key=key)],WD)
wb.save(R+"/keywords/Directory-Keywords.xlsx")
# ---- plan
use=[r for r in AL if r["st"] not in("repeat","under 10")]
P=collections.defaultdict(list); U=collections.defaultdict(list)
for r in use: (P if r["st"] in(OLD,W1,W2,W3,W4) else U)[(r["st"],r["pg"])].append(r)
TARGET={"/":"local business directory","/claim.html":"free business listing","/featured/":"local business listing services","/texas/":"texas business directory","/guides/list-your-business-on-google/":"how do i list my business on google","/guides/free-business-listing-sites/":"free business listing sites","/guides/what-is-a-business-directory/":"what is a business directory","/guides/list-your-business-on-apple-maps-bing-and-yahoo/":"how do i list my business on apple maps","/christian-businesses/":"christian business directory","/black-owned-businesses/":"black owned business directory"}
for (s,p),L in P.items():
    t=TARGET.get(p) or next((r["kw"] for r in L if r["kw"].startswith("businesses in")),None)
    if t: assert any(r["kw"]==t for r in L),(p,t); L.sort(key=lambda r:(r["kw"]!=t,)+key(r))
f=lambda r:f"{r['kw']} ({r['vol']:,}, SD {'n/a' if r['kd'] is None else r['kd']})"
cnt=lambda t,cs:sum(TOWNS[b["town"]]==t and b["cat"] in cs and (cs[0]!="Plumbing" or "plumb" in (b["name"]+b["desc"]).lower()) for b in LISTINGS)
T3=[]
for t in TOWNS.values():
    for n,s,ks,cs in TRADES:
        L=P.get((W3,f"/{sl(t)}-tx/{s}/"),[])
        if L: T3.append((L[0]["vol"],n,t,L[0],cnt(t,cs),f"/{sl(t)}-tx/{s}/"))
T3.sort(key=lambda x:-x[0])
o=[f"# Keyword plan, December 27, 2026","",f"Source: keywords/Directory-Keywords.xlsx. Pulled from the Dominion Keyword Tool (Google autocomplete plus DataForSEO), United States. {len(seeds)-1} main keywords plus one tab that prices {sum(r['seed']=='Texas towns' for r in rows)} Texas town searches.","",
f"{len(AL):,} different keywords. {len(use):,} have 10 or more searches a month and are not repeats. {sum(len(v) for v in P.values()):,} have a page or a planned page. {sum(len(v) for v in U.values()):,} are left out or saved for later, each with a reason. Not sorted: 0.","",
"SD is SEO difficulty, 0 to 100. A 0 often means the tool found too little to measure, so read it as unknown, not as easy. Volumes are monthly averages, and Google gives near-identical searches the same number.",""]
for st,h in((OLD,"Pages that exist now"),(W1,"Wave 1: guides"),(W2,"Wave 2: bigger Texas cities"),(W4,"Community groups")):
    o+=[f"## {h}",""]
    for (s,p),L in sorted(P.items(),key=lambda x:-x[1][0]["vol"]):
        if s==st: o.append(f"- **{p}** target: {f(L[0])}"+(f". Also: {'; '.join(f(r) for r in L[1:9])}" if L[1:] else "")+(f"; and {len(L)-9} more" if len(L)>9 else ""))
    if st==OLD: o.append("- No search at 10 or more was found for these, so they keep the same style of target (businesses in TOWN tx): "+", ".join(f"/{sl(t)}-tx/" for t in TOWNS.values() if (OLD,f"/{sl(t)}-tx/") not in P)+". The how we check, privacy and two featured pages are not aimed at a search.")
    o.append("")
o+=["## Wave 3: one trade in one town","","| Page | Main keyword | Searches | SD | Checked businesses now |","|---|---|---|---|---|"]+[f"| {u} | {r['kw']} | {v:,} | {'n/a' if r['kd'] is None else r['kd']} | {c} |" for v,n,t,r,c,u in T3]+["","## Not used, and saved for later",""]
for (s,p),L in sorted(U.items(),key=lambda x:-len(x[1])): o.append(f"- {p}: {len(L)} keywords. Biggest: {'; '.join(f(r) for r in L[:5])}")
open(R+"/docs/keyword-plan.md","w").write("\n".join(o)+"\n")
print(len(AL),"keywords,",len(use),"at 10+,",sum(len(v) for v in P.values()),"on pages,",sum(len(v) for v in U.values()),"unused or later;",len(P),"pages")
if "-v" in sys.argv: print("\n".join(o))
