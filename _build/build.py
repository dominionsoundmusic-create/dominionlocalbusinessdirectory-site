#!/usr/bin/env python3
"""Builds the directory into the repo root. Edit listings.py, then: python3 _build/build.py"""
import os,re,json,html,shutil,glob,hashlib,datetime
from PIL import Image
from listings import *
from urllib.parse import quote_plus
from towninfo import INFO
from premium import PREMIUM,OWN,S as SOC
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S="https://dominionlocalbusinessdirectory.com"
WDP=next((d for d in ("/home/claude/dominionwebdesignpro-site/dist/images/","/home/claude/dominionsoundmusic-create/dominionwebdesignpro-site/dist/images/") if os.path.isdir(d)),"")
e=html.escape
slug=lambda s:re.sub(r"[^a-z0-9]+","-",s.lower().replace("'","")).strip("-")
SRC={"main-street-derrick":WDP+"heroes/kilgore-tx-hero.jpg","shop-lights":WDP+"heroes/marshall-tx-hero.jpg","main-street-sunset":WDP+"cities/longview-tx.jpg","main-street-morning":WDP+"cities/gilmer-street.jpg","pines-road":WDP+"body/east-texas-pines.jpg","shop-window":WDP+"body/marshall-holiday-shopfront.jpg","owner-laptop":WDP+"cities/kilgore-business.jpg","brick-street":R+"/images/dir-06-og.jpg","oak-pasture":R+"/images/dir-07-texas.jpg","strip-center":WDP+"body/houston-strip-center.jpg","palm-walk":WDP+"heroes/houston-tx-hero.jpg","pine-path":WDP+"heroes/kingwood-tx-hero.jpg","brick-corner":WDP+"cities/mckinney-hero.jpg","sidewalk-shops":WDP+"body/dallas-neighborhood-shops.jpg","river-tubes":WDP+"body/new-braunfels-river-outfitter.jpg","antique-shop":WDP+"heroes/gladewater-tx-hero.jpg","golden-street":WDP+"cities/et-street-b.jpg","shop-counter":WDP+"body/kyle-family-shop-counter.jpg","brick-block":WDP+"body/waco-downtown-shops.jpg","coffee-counter":WDP+"body/san-marcos-campus-area-shop.jpg","shop-shelves":WDP+"body/leander-new-storefront-opening.jpg","sidewalk-bookshop":WDP+"heroes/decatur-ga-hero.jpg","plant-window":WDP+"body/decatur-ga-storefront-window.jpg","kitchen-line":WDP+"cities/atlanta-small-business.jpg","auto-bays":WDP+"samples/piney-ridge-auto-care.jpg","ac-unit":WDP+"samples/pineywoods-comfort-hvac.jpg"}
ALT={"main-street-derrick":"Small-town street with brick shops, a pickup and an old oil derrick","shop-lights":"Woman opening the door of a downtown shop with lights in the trees","main-street-sunset":"Small-town main street at sunset","main-street-morning":"Brick storefronts and parked cars on a sunny main street","pines-road":"Two-lane road through tall East Texas pines","shop-window":"Shop owner setting up a lighted store window in the evening","owner-laptop":"Business owner typing at a desk by a window","brick-street":"Brick storefronts with awnings along a quiet downtown street","oak-pasture":"Oak tree and fence in a Texas pasture at sunset","strip-center":"Row of small shops with a covered walk and parking in front","palm-walk":"Man walking into a shop beside a parking lot with palm trees","pine-path":"Person walking a trail through tall pines","brick-corner":"Old brick storefronts along a quiet street in the evening","sidewalk-shops":"Shop owner sweeping the sidewalk in front of brick storefronts","river-tubes":"River stand with stacked inner tubes and life jackets","antique-shop":"Shopkeeper arranging glassware in an antique shop","golden-street":"Main street with parked cars in low golden sun","shop-counter":"Shop owner checking her phone behind the counter","brick-block":"Two-story brick shops on a sunny downtown block","coffee-counter":"Barista wiping the counter of a coffee shop","shop-shelves":"Owner stocking shelves in a small shop","sidewalk-bookshop":"Bookseller setting out books beside a tree-lined sidewalk","plant-window":"Shop worker watering flowers and plants outside a brick storefront","kitchen-line":"Cook finishing a plate of food in a restaurant kitchen","auto-bays":"Auto repair shop with cars on lifts in open bays","ac-unit":"Technician working on an air conditioning unit beside a house"}
DIM={}
os.makedirs(R+"/images/w",exist_ok=True)
for k,p in SRC.items():
    big=f"{R}/images/{k}.jpg"
    if not os.path.exists(big):
        Image.open(p).convert("RGB").save(big,quality=84)
    im=Image.open(big); DIM[k]=im.size
    for w in (480,800,1200,1600,1920):
        o=f"{R}/images/w/{k}-{w}.webp"
        if w<=im.width and not os.path.exists(o): im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(o,quality=78)
def srcset(k): return ", ".join(f"/images/w/{k}-{w}.webp {w}w" for w in (480,800,1200,1600,1920) if w<=DIM[k][0])
def img(k,hero=False):
    w,h=DIM[k]; a='fetchpriority="high" loading="eager"' if hero else 'loading="lazy"'
    return f'<img src="/images/{k}.jpg" srcset="{srcset(k)}" sizes="{"100vw" if hero else "(max-width:800px) 92vw, 46vw"}" alt="{ALT[k]}" width="{w}" height="{h}" {a} decoding="async">'
def media(src,key,alt):
    """Put a premium photo through the same image pipeline."""
    big=f"{R}/images/{key}.jpg"
    if not os.path.exists(big): Image.open(src).convert("RGB").save(big,quality=84)
    im=Image.open(big); DIM[key]=im.size; ALT[key]=alt
    if im.width>1920: im=im.resize((1920,round(im.height*1920/im.width)),Image.LANCZOS); im.save(big,quality=84); DIM[key]=im.size
    for w in (480,800,1200,1600,1920):
        o=f"{R}/images/w/{key}-{w}.webp"
        if w<=im.width and not os.path.exists(o): im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(o,quality=80)
def keep(src,dst):
    """Copy a source file in when it is on this machine; otherwise the copy already in the repo is used."""
    if os.path.exists(src): shutil.copy(src,dst)
    assert os.path.exists(dst),dst
for P in PREMIUM:
    s=P["slug"]; media(P["hero"],s+"-cover",P["heroalt"]); media(P["video"]["poster"],s+"-video",P["video"]["h"])
    for i,(f,a) in enumerate(P["gallery"],1): media(f,f"{s}-{P.get('gk','')}{i:02}",a)
    if "pray" in P: media(P["pray"]["img"],s+"-prayer",P["pray"]["alt"])
    ex=P["logo"].rsplit(".",1)[1]; P["logou"]=f"/images/{s}-logo.{ex}"; keep(P["logo"],R+P["logou"])
    if "file" in P["video"]: os.makedirs(R+"/video",exist_ok=True); keep(P["video"]["file"],f"{R}/video/{s}.mp4")
CSS=open(R+"/_build/site.css").read(); CSS=re.sub(r"\s*\n\s*","",re.sub(r"/\*.*?\*/","",CSS,flags=re.S))
GA=re.search(r"<script>\s*/\* GA4, delayed.*?</script>",open(R+"/_build/ga.html").read(),re.S).group(0)
JS=open(R+"/_build/site.js").read(); open(R+"/site.js","w").write(JS)
NAV=[("/#listings","All listings"),("/texas/","Texas"),("/how-we-check/","How we check"),("/claim.html","Add your business")]
LINE="A free local business directory for all 50 states, where every listing is checked before it is posted and shows the date it was checked."
NAME="Dominion Local Business Directory"
ORG={"@type":"Organization","@id":S+"/#org","name":NAME,"url":S+"/","logo":S+"/images/dominion-logo.svg","description":LINE,"slogan":LINE,"areaServed":{"@type":"Country","name":"United States"},"founder":{"@type":"Person","name":"Maurice Johnson"},"parentOrganization":{"@type":"Organization","name":"Dominion Digital Group"}}
SITE={"@type":"WebSite","@id":S+"/#site","name":NAME,"url":S+"/","description":LINE,"publisher":{"@id":S+"/#org"},"inLanguage":"en-US"}
# Real dates: a page gets a new date only when its own words change. Kept in dates.json.
DF=R+"/_build/dates.json"; DATES=json.load(open(DF)) if os.path.exists(DF) else {}
TODAY=os.environ.get("BUILD_DATE") or datetime.date.today().isoformat()
def modified(path,*parts):
    h=hashlib.sha1(re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," "," ".join(parts))).encode()).hexdigest()[:12]
    if DATES.get(path,{}).get("h")!=h: DATES[path]={"h":h,"d":TODAY}
    return DATES[path]["d"]
def nice(d): x=datetime.date.fromisoformat(d); return f"{x:%B} {x.day}, {x.year}"
def page(path,title,desc,h1,sub,hero,body,faqs=(),ld=(),cta=True,noindex=False,top='',crumb=None):
    url=S+"/"+path.replace("index.html","")
    mod=modified(path,title,desc,h1,sub,body,*[q+a for q,a in faqs])
    lds=[ORG,SITE,{"@type":"WebPage","@id":url,"url":url,"name":title,"description":desc,"isPartOf":{"@id":S+"/#site"},"about":{"@id":S+"/#org"},"primaryImageOfPage":f"{S}/images/{hero}.jpg","dateModified":mod,"inLanguage":"en-US"}]+[{k:v for k,v in x.items() if k!="@context"} for x in ld]
    if crumb:
        tr=[("Home","/")]+list(crumb)
        lds.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":nm,"item":S+u if u else url} for i,(nm,u) in enumerate(tr)]})
        top='<nav class="crumb" aria-label="Breadcrumb">'+" / ".join(f'<a href="{u}">{e(nm)}</a>' if u else f'<span aria-current="page">{e(nm)}</span>' for nm,u in tr)+"</nav>"+top
    fh=""
    if faqs:
        lds.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
        fh='<section class="gold"><h2>Questions people ask</h2><div class="faqs">'+"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in faqs)+"</div></section>"
    assert len(title)<=62,(len(title),title); assert len(desc)<=160,(len(desc),desc)
    out=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{S}/images/{hero}.jpg"><meta property="og:image:width" content="{DIM[hero][0]}"><meta property="og:image:height" content="{DIM[hero][1]}"><meta property="og:image:alt" content="{e(ALT[hero])}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="/fonts/inter-latin-var.woff2" crossorigin><link rel="preload" as="image" imagesrcset="{srcset(hero)}" imagesizes="100vw" fetchpriority="high">
<style>{CSS}</style><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":lds},ensure_ascii=False).replace("</","<"+chr(92)+"/")}</script>
{GA}</head><body><a class="skip" href="#main">Skip to the page</a>
<aside class="quote notranslate" translate="no" aria-label="Saying"><p>&ldquo;I believe the unbelievable, I receive the impossible, because it&rsquo;s doable.&rdquo; <b>&mdash; Jesse Duplantis</b></p></aside>
<header><a href="/" class="logo notranslate" aria-label="Dominion Local Business Directory home"><img src="/images/dominion-logo.svg" alt="Dominion Local Business Directory" width="370" height="64"></a>
<nav id="nav" aria-label="Main">{"".join(f'<a href="{u}">{t}</a>' for u,t in NAV)}</nav>
<span class="lang notranslate" translate="no" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true" aria-label="English">EN</button><button type="button" data-lang="es" aria-pressed="false" aria-label="Espa&ntilde;ol">ES</button></span>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button></header>
<main id="main"><section class="hero">{img(hero,True)}<div>{top}<h1>{h1}</h1><p>{sub}</p>{'<p class="btns"><a class="btn" href="/claim.html">Add your business free</a><a class="btn ghost" href="/#listings">See the listings</a></p>' if cta else ''}</div></section>
<div class="listen" hidden><button type="button" id="listen">Listen to this page</button></div>
{body}{fh}</main>
<footer><p class="fl">{"".join(f'<a href="/{t}-tx/">{n}</a>' for t,n in TOWNS.items())}</p><p class="fl"><a href="/texas/">All Texas</a>{"".join(f'<a href="{u}">{t}</a>' for u,t in NAV[2:])}<a href="/featured/">Get a featured page</a><a href="/privacy/">Privacy</a></p>
<p>Dominion Local Business Directory is open to businesses in all 50 states. It is run by Maurice Johnson of Dominion Digital Group in East Texas. He also runs <a href="https://dominionwebdesignpro.com/">Dominion Web Design Pro</a>, which builds websites for small businesses. A listing here is not a recommendation or a review.</p>
<p>The quotation above is shared as an encouraging saying. Jesse Duplantis and Jesse Duplantis Ministries are not connected with this website in any way. They did not write, review or endorse it.</p>
<p>This page was last changed on {nice(mod)}.</p>
<p>&copy; 2026 Dominion Local Business Directory. Designed by <a href="https://dominionwebdesignpro.com/">Dominion Web Design Pro</a></p></footer>
<div id="google_translate_element" hidden></div><script src="/site.js" defer></script></body></html>'''
    f=os.path.join(R,path); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w").write(out); return url
def card(b):
    ad=(b["street"]+", " if b["street"] else "")+TOWNS[b["town"]]+", TX"+(" "+b["zip"] if b["zip"] else "")
    tel=re.sub(r"\D","",b["phone"]); sl=slug(b["name"])
    return f'''<article class="card" id="{sl}" data-t="{b["town"]}" data-c="{e(b["cat"])}"><h3 class="notranslate">{e(b["name"])}</h3><div><p class="cat">{e(b["cat"])}</p><p>{e(b["desc"])}</p><dl><dt>Where</dt><dd class="notranslate">{e(ad)}</dd>{f"<dt>Hours</dt><dd>{e(b['hours'])}</dd>" if b["hours"] else ""}</dl><p class="act"><a class="btn" href="tel:+1{tel}">Call {b["phone"]}</a><a class="btn ghost2" href="{b["url"]}" target="_blank" rel="noopener">Visit website</a></p><p class="fix"><a href="/claim.html?business={quote_plus(b["name"])}">Is this yours? Fix it or take it off</a></p></div></article>'''
KIND={"Auto Repair":"AutoRepair","Florist":"Florist","Plumbing":"Plumber","Heating, Air and Plumbing":"HVACBusiness","Restaurant":"Restaurant","Bakery":"Bakery","Jeweler":"JewelryStore"}
def lb(b):
    a={"@type":"PostalAddress","addressLocality":TOWNS[b["town"]],"addressRegion":"TX","addressCountry":"US"}
    if b["street"]: a["streetAddress"]=b["street"]
    if b["zip"]: a["postalCode"]=b["zip"]
    return {"@type":KIND.get(b["cat"],"LocalBusiness"),"name":b["name"],"description":b["desc"],"telephone":"+1-"+b["phone"],"url":b["url"],"address":a}
def two(k,h,ps,flip=False): return f'<section class="two{" flip" if flip else ""}"><div><h2>{h}</h2>{ps}</div><figure>{img(k)}</figure></section>'
urls=[]
def feat(P):
    u=f"/listing/{P['slug']}/"
    return f'''<article class="feat"><a href="{u}" tabindex="-1" aria-hidden="true">{img(P["slug"]+"-cover")}</a><div><p class="flag">Featured</p><h3 class="notranslate">{e(P["name"])}</h3><p class="cat">{e(P["cat"])}, {P["town"]}, Texas</p><p>{e(P["short"])}</p><p class="act"><a class="btn" href="{u}">See photos and video</a></p><p class="own">{OWN}</p></div></article>'''
FEAT='<section class="navy"><h2>Featured businesses</h2><p>A featured business has its own page with photos, a video and a message form.</p><div class="feats">'+"".join(feat(P) for P in PREMIUM)+'</div><div class="deal"><p><b>The first ten featured pages are free for three months.</b> No card needed. After that a page is $19 a month or $149 a year, only if you decide to keep it.</p><p><a class="btn" href="/featured/">Get a featured page</a></p></div></section>'
NOSITE='''<section class="gold" id="website"><h2>No website yet?</h2><p>Tick the website box on the form and we will make you a free sample home page to look at. You do not have to buy it. The samples and websites come from <a href="https://dominionwebdesignpro.com/">Dominion Web Design Pro</a>, which is run by the same man who runs this directory.</p><p>You can be listed here with or without a website.</p></section>'''
PLANS='''<section id="choices"><h2>Two ways to be listed</h2><div class="plans"><div class="plan"><h3>Free listing</h3><p class="price">$0, and it stays free</p><ul><li>Business name, town, phone, website and hours</li><li>A short description</li><li>Your logo and one photo</li></ul><p><a class="btn" href="/claim.html#form">Add your business free</a></p></div><div class="plan"><h3>Featured page</h3><p class="price">$19 a month or $149 a year</p><p class="first">The first ten are free for three months</p><ul><li>Your own page in the directory</li><li>Your logo, up to ten photos and a video</li><li>Social media links and a special offer</li><li>A form so customers can write to you</li><li>A spot with the featured businesses on the home page</li></ul><p><a class="btn" href="/featured/#form">Get a featured page</a></p></div></div><p>You do not need a card to start a featured page, and nothing charges by itself. Before the three months are up, we ask if you want to keep it. If you say no, you go back to the free listing.</p></section>'''
BY={b["name"]:b["town"] for b in LISTINGS}
cats=sorted({b["cat"] for b in LISTINGS}); n=len(LISTINGS)
HERO={"longview":"main-street-sunset","tyler":"brick-street","kilgore":"main-street-derrick","gilmer":"main-street-morning","marshall":"shop-lights","henderson":"golden-street","lindale":"shop-counter","nacogdoches":"antique-shop","waco":"brick-block","waxahachie":"brick-corner","georgetown":"sidewalk-shops","new-braunfels":"river-tubes","katy":"strip-center","missouri-city":"palm-walk","conroe":"pine-path"}
tc="".join(f'<a class="town" href="/{t}-tx/">{img(HERO[t])}<b>{nm}</b><span>{sum(b["town"]==t for b in LISTINGS)} businesses</span></a>' for t,nm in TOWNS.items())
def ty(cat,k,h,t):
    c=sum(b["cat"]==cat for b in LISTINGS)
    return f'<a class="type" href="/?type={quote_plus(cat)}#listings">{img(k)}<b>{h}</b><span>{t}</span><em>See {c} listings</em></a>'
TYPES='<section class="types"><h2>What do you need today?</h2><div class="typerow">'+ty("Auto Repair","auto-bays","Auto repair","Brakes, tires, engines and body work.")+ty("Heating, Air and Plumbing","ac-unit","Heating and air","Repair and new systems. Some also do plumbing.")+ty("Florist","plant-window","Flowers","Bouquets, funeral flowers and local delivery.")+ty("Restaurant","kitchen-line","Places to eat","Barbecue, Tex-Mex, Italian, pie and more.")+'</div></section>'
search=f'''<form class="search" id="search" role="search" hidden><label>What are you looking for?<input id="q" type="search" placeholder="Try flowers or brakes" autocomplete="off"></label><label>Type of business<select id="c"><option value="">All types</option>{"".join(f"<option>{e(c)}</option>" for c in cats)}</select></label><label>Town<select id="t"><option value="">All towns</option>{"".join(f'<option value="{t}">{nm}</option>' for t,nm in TOWNS.items())}</select></label></form><p id="count" role="status">{n} businesses</p>'''
rank={}
for b in LISTINGS:
    rank[b["name"]]=sum(1 for x in rank if BY[x]==b["town"])
MIX=sorted(LISTINGS,key=lambda b:rank[b["name"]])
steps='<ol class="steps"><li><b>Find it.</b> We look for a local business that has its own website.</li><li><b>Check it.</b> We copy the phone number and address from that website, and nowhere else.</li><li><b>Date it.</b> We write down the day we looked. If something changes, the owner can tell us.</li></ol>'
urls.append(page("index.html","Local Business Directory for All 50 States | Dominion","A free local business directory for all 50 states, built one checked business at a time. See the first Texas listings or add your business free.","A local business directory with checked listings",f"Local community pages across the U.S., opening one community at a time. We check every business before we list it. Texas is first, with {n} businesses in {len(TOWNS)} communities.","sidewalk-bookshop",
 f'{TYPES}<section id="listings"><h2>Search the whole list</h2>{search}<div class="grid">{"".join(card(b) for b in MIX)}</div><p id="morep" hidden><button class="btn" type="button" id="more">Show all {n} businesses</button></p><p id="none" hidden>Nothing matches yet. Try a different word, or <a href="/claim.html">tell us who we should add</a>.</p><p>Details last checked {CHECKED}. Hours can change on holidays, so call before you drive.</p></section>'
 +FEAT+f'<section id="towns"><h2>Local community pages: Texas</h2><p>Texas is the first state open, and other states come next. Do you own a business somewhere else? <a href="/claim.html">Add it free</a> and help us open your community.</p><div class="towns">{tc}</div></section>'
 +f'<section><h2>How a business gets on this list</h2>{steps}<p><a href="/how-we-check/">Read how we check each listing</a></p></section>'
 +two("shop-window","Own a business? Any town, any state",'<p>A listing is free. Send us your business name, phone number, town, state and what you do, and we will check it and add it. You do not need a website to be listed.</p><p>The free listing stays free, and we do not ask for a card.</p><p><a class="btn" href="/claim.html">Add your business free</a></p>')
 +two("pines-road","One community at a time",f'<p>This directory is for the whole country, and it began with 25 businesses in five Texas towns. Today it has {n} businesses in {len(TOWNS)} communities. We would rather have a short list you can trust than a long one full of wrong numbers. Each new town and state opens when we have real, checked businesses to put in it.</p>',True),
 [("Which places does the directory cover?",f"Businesses in all 50 states can join. The pages open now are in Texas: "+", ".join(list(TOWNS.values())[:-1])+" and "+list(TOWNS.values())[-1]+". We add new places as we check businesses there."),("Does it cost anything to be listed?","No. A listing is free, and we do not ask for a card."),("How do you check the businesses?","We read the phone number, address and hours on the business's own website and write down the date we looked. If an owner has no website, we confirm the details with the owner."),("Are these businesses recommended?","No. We confirm the contact details, not the quality of the work. Ask for references and compare prices before you hire anyone."),("My business is listed and I did not ask for it. What can I do?","Use the link on your listing to correct it or have it taken off. Either one is free.")],
 []))
INTRO={"longview":("Businesses in Longview, Texas","Plumbers, a florist, a tree service, and heating and air, each with a phone number we checked.","Three of these five handle plumbing, and all three list emergency help day and night."),
"tyler":("Businesses in Tyler, Texas","Auto repair shops, pest control and barbecue in Tyler, with phone numbers we checked.","Three of the five are auto repair shops. Only one of them lists Saturday hours, so check before you drive over on a weekend."),
"kilgore":("Businesses in Kilgore, Texas","Furniture repair, two auto shops, a florist and a downtown restaurant in Kilgore.","Kilgore grew up around the East Texas oil field, and copies of the old derricks are still part of its downtown. These five cover everyday needs, from a chair that needs fixing to supper on Broadway."),
"gilmer":("Businesses in Gilmer, Texas","Tires, plumbing, two florists and a winery in and around Gilmer.","Gilmer is the home of the East Texas Yamboree. Two of these businesses are flower shops, so call both if you need something quickly."),
"marshall":("Businesses in Marshall, Texas","Heating and air, two florists and a downtown cafe in Marshall.","The two heating and air companies here both list help after hours. Marshall Floral Co. and The Blue Frog are on the same downtown street."),
"henderson":("Businesses in Henderson, Texas","Heating and air, a florist, auto repair and a restaurant in Henderson.","Henderson is the county seat of Rusk County. Two of these five are heating and air companies, so you can call both and compare prices before the next cold snap."),
"lindale":("Businesses in Lindale, Texas","Barbecue, live music, a jeweler, a florist and heating and air in Lindale.","Lindale sits off Interstate 20, just north of Tyler. The flower shop and the jeweler both list Saturday hours."),
"nacogdoches":("Businesses in Nacogdoches, Texas","Tires, truck and auto repair, two florists and barbecue in Nacogdoches.","Nacogdoches calls itself the oldest town in Texas. Three of these five say they have been open for 50 years or more. Of the two repair shops, Herman Power Tire is the one that lists Saturday hours."),
"waco":("Businesses in Waco, Texas","Tex-Mex, flowers, plumbing, heating, air and appliance repair in Waco.","Waco is on the Brazos River, about halfway between Dallas and Austin. Only the plumber here lists a phone line that is answered around the clock."),
"waxahachie":("Businesses in Waxahachie, Texas","Two florists, two auto shops and wood-fired pizza in Waxahachie.","Waxahachie is the county seat of Ellis County and is known as the Gingerbread City for its Victorian homes. Neither florist and neither auto shop lists weekend hours, so plan ahead."),
"georgetown":("Businesses in Georgetown, Texas","Restaurants near the square, a florist and a transmission shop in Georgetown.","Georgetown is called the Red Poppy Capital of Texas. All three restaurants here are on or near the courthouse square and open every day of the week."),
"new-braunfels":("Businesses in New Braunfels, Texas","An old downtown bakery, a florist, two auto shops and a plumber in New Braunfels.","German settlers founded New Braunfels in 1845, and the bakery on this page dates from 1868. The bakery and the florist are both on Seguin Avenue."),
"katy":("Businesses in Katy, Texas","Plumbing, heating and air, two florists and two auto shops in Katy.","Katy is west of Houston, and its addresses spread over several ZIP codes. Check the ZIP on each listing to see which side of town it is on."),
"missouri-city":("Businesses in Missouri City, Texas","Three local restaurants, a body shop and an auto repair shop in Missouri City.","Missouri City is southwest of Houston, mostly in Fort Bend County. Two of these restaurants are on Cartwright Road, one for breakfast and lunch and the other for Italian food at lunch or dinner."),
"conroe":("Businesses in Conroe, Texas","Pie, a bakery, flowers and plants, a plumber and auto repair in Conroe.","Conroe is the county seat of Montgomery County, north of Houston. Two of these five are bakeries or pie shops, and both are open on Saturday.")}
SEC={"longview":"owner-laptop","tyler":"oak-pasture","kilgore":"shop-window","gilmer":"pines-road","marshall":"owner-laptop","henderson":"shop-shelves","lindale":"owner-laptop","nacogdoches":"pines-road","waco":"coffee-counter","waxahachie":"shop-counter","georgetown":"coffee-counter","new-braunfels":"shop-window","katy":"shop-shelves","missouri-city":"owner-laptop","conroe":"shop-counter"}; SEC2={"longview":"pines-road","tyler":"shop-window","kilgore":"oak-pasture","gilmer":"shop-window","marshall":"oak-pasture","henderson":"pines-road","lindale":"oak-pasture","nacogdoches":"shop-window","waco":"oak-pasture","waxahachie":"brick-street","georgetown":"oak-pasture","new-braunfels":"sidewalk-shops","katy":"coffee-counter","missouri-city":"shop-window","conroe":"shop-lights"}
REG=[["longview","tyler","kilgore","gilmer","marshall","henderson","lindale","nacogdoches"],["waco","waxahachie","georgetown","new-braunfels"],["katy","missouri-city","conroe"]]
RN=["East Texas","Central Texas","Houston area"]
def local(t):
    h,ps,_,src=INFO[t]
    return f'<section class="local"><h2>{h}</h2>'+"".join(f"<p>{e(p)}</p>" for p in ps)+'<p class="src">Where we read this: '+", ".join(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n,u in src)+'.</p></section>'
for t,nm in TOWNS.items():
    bs=[b for b in LISTINGS if b["town"]==t]; h,s,i=INTRO[t]
    ol=[f'<a href="/{x}-tx/">{y}</a>' for x,y in TOWNS.items() if x!=t and x in next(g for g in REG if t in g)]; others=", ".join(ol[:-1])+" and "+ol[-1]
    q=[(f"Which {nm} businesses are on this list?",", ".join(b["name"] for b in bs[:-1])+" and "+bs[-1]["name"]+"."),(f"How do I add my {nm} business?","Fill out the free form on the Add your business page. We check the details before we post them."),("When was this page checked?",f"Every listing on this page was read against the business's own website on {CHECKED}.")]
    urls.append(page(f"{t}-tx/index.html",f"Businesses in {nm}, TX | Local Business Directory",f"{nm}, Texas businesses with phone numbers, addresses and hours checked on their own websites: "+{"longview":"plumbing, flowers and trees.","tyler":"auto repair, pests, barbecue.","kilgore":"repairs, flowers and food.","gilmer":"tires, plumbing and flowers.","marshall":"heating and air, flowers.","henderson":"heating and air, auto repair.","lindale":"barbecue, jewelry, flowers.","nacogdoches":"tires, flowers, barbecue.","waco":"Tex-Mex, plumbing, flowers.","waxahachie":"auto repair, flowers.","georgetown":"food, flowers, auto repair.","new-braunfels":"auto repair, bakery.","katy":"plumbing, flowers, cars.","missouri-city":"food and auto repair.","conroe":"pie, plumbing, plants."}[t],h,s,HERO[t],
     f'<section><h2>{len(bs)} {nm} businesses</h2><p>{i}</p><div class="grid">{"".join(card(b) for b in bs)}</div><p>Details last checked {CHECKED}.</p></section>'
     +local(t)+f'<section class="navy two"><div><h2>Own a business in {nm}?</h2><p>{INFO[t][2]}</p><p>To be on this page, send us the basics. The listing is free, with or without a website.</p><p><a class="btn" href="/claim.html">Add a {nm} business</a></p></div><figure>{img(SEC[t])}</figure></section>'
     +two(SEC2[t],"Look in a nearby town",f"<p>We also list businesses in {others}. If you need work done at your home, ask whether they will come to {nm}.</p><p><a href=\"/texas/\">See every Texas community</a></p>",True),
     q,[{"@type":"ItemList","name":f"Local businesses in {nm}, Texas","numberOfItems":len(bs),"itemListElement":[{"@type":"ListItem","position":k+1,"item":lb(b)} for k,b in enumerate(bs)]}],crumb=[("Texas","/texas/"),(nm,"")]))
tx="".join(f'<h3>{RN[i]}</h3><div class="towns">'+"".join(f'<a class="town" href="/{t}-tx/">{img(HERO[t])}<b>{TOWNS[t]}</b><span>{", ".join(sorted({b["cat"].replace("Heating, Air and Plumbing","Heating and Air").replace("Woodwork and Furniture Repair","Woodwork") for b in LISTINGS if b["town"]==t}))}</span></a>' for t in g)+"</div>" for i,g in enumerate(REG))
urls.append(page("texas/index.html",f"Texas Business Directory | {len(TOWNS)} Local Communities","Local businesses in 15 Texas communities, from Katy to Kilgore, with phone numbers and addresses checked on each business's own website.","Texas business directory",f"{n} checked local businesses in {len(TOWNS)} communities. Pick yours.","oak-pasture",
 f'<section class="navy regions"><h2>Choose a community</h2>{tx}</section>'
 +two("shop-window","Your town is not here yet?",'<p>Send us your business anyway. When we have a few from your town, we open a page for it. A listing is free, and you do not need a website.</p><p><a class="btn" href="/claim.html">Add a Texas business</a></p>')
 +two("owner-laptop","What you get on each page",'<p>Each community page has local businesses with a phone number, address and hours we read on the business\'s own website. We leave a line out when the website does not show it.</p><p>The list covers everyday needs first: car repair, plumbing, heating and air, flowers and places to eat.</p>',True),
 [("Which Texas communities are open now?",", ".join(list(TOWNS.values())[:-1])+" and "+list(TOWNS.values())[-1]+"."),("Will you add more Texas towns?","Yes. We open a community when we have real, checked businesses to put in it."),("Is it free to add a Texas business?","Yes. Fill out the form on the Add your business page.")],crumb=[("Texas","")]))
opt="".join(f"<option>{e(c)}</option>" for c in cats)
form=f'''<form name="free-listing" method="POST" action="/thanks/" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="company-fax" class="form"><input type="hidden" name="form-name" value="free-listing"><p class="hp"><label>Leave this empty <input name="company-fax" tabindex="-1" autocomplete="off"></label></p>
<label>What do you need?<select name="request" id="request" required><option>Add my business (free)</option><option>Fix my listing</option><option>Take my listing off</option><option>Ask about a featured page</option></select></label>
<label>Business name<input name="business" id="business" required autocomplete="organization"></label><label>Your name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label><label>Business phone<input type="tel" name="phone" required autocomplete="tel"></label>
<label>Town and state<input name="town" required placeholder="Atlanta, Georgia"></label><label>Type of business<select name="type" required><option value="">Choose one</option>{opt}<option>Something else</option></select></label>
<label class="w">Website or Facebook page, if you have one<input name="website" placeholder="www."></label>
<label class="w tick"><input type="checkbox" name="wants-website-sample" value="yes"> <span>I do not have a website, or mine needs work. Please make me a free sample to look at.</span></label>
<label class="w">What should we know?<textarea name="details" rows="5" placeholder="What you do, your hours, or what needs fixing"></textarea></label>
<label>Your logo, if you have one<input type="file" name="logo" accept="image/*"></label><label>A photo of your business or your work<input type="file" name="photo" accept="image/*"></label><label class="w tick"><input type="checkbox" name="photo-permission" value="yes"> <span>These pictures are mine, or I have permission to use them, and you may show them on my listing.</span></label><p class="w" id="ferr" role="alert" hidden></p><p class="w"><button class="btn" type="submit">Send it</button></p><p class="w">We use this only to handle your listing and to write back to you about it. If you tick the website box, we also use it to make your sample. See our <a href="/privacy/">privacy page</a>.</p></form>'''
urls.append(page("claim.html","Free Business Listing | Add Your Business in Any State","Get a free business listing in our local directory, in any state. You can also fix a listing or have one taken off. No card or website needed.","Get a free business listing","Businesses in all 50 states are welcome. Send us the basics and we will check them and post your listing. You can also use this form to fix a listing or have it taken off.","shop-lights",
 f'<section class="navy" id="form"><h2>Tell us about your business</h2>{form}</section>'+PLANS+NOSITE
 +two("owner-laptop","What happens next",'<p>A person reads every form. We check the phone number and town, write a short description and email you when it is posted. You will hear from us within two business days. If something does not match, we ask you first.</p><p>If you want a listing taken off, tell us which one. You do not have to give a reason.</p>')
 +two("oak-pasture","What a free listing includes",'<ul><li>Your business name, town and phone number</li><li>Your address and hours, if you want them shown</li><li>A link to your website or Facebook page</li><li>A short, plain description of what you do</li><li>Your logo and one photo</li></ul>',True),
 [("Is it really free?","Yes. The free listing stays free, and we do not ask for a card. A featured page is a bigger, paid choice, and you never have to get one to stay on the list."),("Do I need a website?","No. A working phone number and a town are enough."),("Can I ask you to remove my business?","Yes. Choose Take my listing off, and we will remove it.")],cta=False,crumb=[("Add your business","")]))
urls.append(page("how-we-check/index.html","How We Check Each Listing | Local Directory","See where our business details come from, what we check, what we do not check, and how owners can fix a listing or have it removed.","How we check each listing","Where the details come from, what we promise and what we do not.","main-street-morning",
 f'<section><h2>Where the details come from</h2><p>We start by looking for local businesses that have their own website. Then we open that website and read the phone number, address and hours there. We do not copy listings from Google, Yelp or other directories.</p>{steps}<p>Every website behind the {n} listings here now was opened on {CHECKED}. We left out businesses when the website was broken, had not been kept up, or showed two different phone numbers for the same office.</p><p>Some owners do not have a website. When one of them sends us a form, we confirm the details with the owner before we post the listing.</p></section>'
 +'<section class="navy two"><div><h2>What we do not check</h2><p>We do not test anyone\'s work, and we do not confirm licenses, insurance or prices. When a description says how long a company has been in business, that is what the company says about itself.</p><p>Before you hire someone, ask for proof of insurance, a written price and a couple of references.</p></div><figure>'+img("owner-laptop")+'</figure></section>'
 +two("pines-road","Who runs this",'<p>Maurice Johnson runs this directory from East Texas. He also builds websites through Dominion Web Design Pro. When a listed business is one of his website customers, the listing says so.</p><p>No business paid to be on this list. A featured page is a bigger listing with photos and a video. The first two belong to Maurice, and each one says so. If a business ever pays for its featured page, the page will say that too.</p>',True),
 [("Did the businesses ask to be listed?","Not all of them. We started the list with public contact details. Any owner can fix or remove a listing for free."),("Do you post reviews?","No. We do not have reviews or star ratings."),("How do I report a wrong number?","Use the link at the bottom of any listing and tell us what is wrong.")],crumb=[("How we check","")]))
ff='''<section class="navy" id="form"><h2>Send us what goes on your page</h2><form id="feat" name="featured-page" method="POST" action="/thanks/" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="company-fax" class="form"><input type="hidden" name="form-name" value="featured-page"><p class="hp"><label>Leave this empty <input name="company-fax" tabindex="-1" autocomplete="off"></label></p>
<label>Your name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Business name<input name="business" required autocomplete="organization"></label><label>Town and state<input name="town-state" required placeholder="Longview, TX"></label>
<label>Phone number for customers<input type="tel" name="phone" autocomplete="tel"></label><label>Website, if you have one<input name="website" inputmode="url"></label>
<label class="w tick"><input type="checkbox" name="wants-website-sample" value="yes"> <span>I do not have a website, or mine needs work. Please make me a free sample to look at.</span></label>
<label class="w">What do you do, and what should people know about you?<textarea name="about" rows="5" required></textarea></label>
<label class="w">A special offer or something new, if you have one<input name="offer"></label>
<fieldset class="w soc-f"><legend>Your social media pages</legend><p>Fill in only the ones you have. A link or your user name is fine.</p><div class="plain"><label>Facebook<input name="facebook" autocapitalize="none" spellcheck="false" placeholder="facebook.com/yourpage"></label><label>Instagram<input name="instagram" autocapitalize="none" spellcheck="false" placeholder="@yourname"></label><label>TikTok<input name="tiktok" autocapitalize="none" spellcheck="false" placeholder="@yourname"></label><label>YouTube channel<input name="youtube" autocapitalize="none" spellcheck="false" placeholder="youtube.com/@yourname"></label><label>LinkedIn<input name="linkedin" autocapitalize="none" spellcheck="false" placeholder="linkedin.com/company/yourname"></label><label>Pinterest<input name="pinterest" autocapitalize="none" spellcheck="false" placeholder="pinterest.com/yourname"></label><label>X (Twitter)<input name="x-twitter" autocapitalize="none" spellcheck="false" placeholder="@yourname"></label><label>Any other page<input name="other-page" autocapitalize="none" spellcheck="false"></label></div></fieldset>
<label class="w">A link to one video to show on your page, from YouTube or Facebook<input name="video-link" inputmode="url" placeholder="https://"></label>
<label class="w">Your logo<input type="file" name="logo" id="flogo" accept="image/*"></label>
<div class="w" id="pick" hidden><label for="fpics">Your photos, up to 10</label><input type="file" id="fpics" accept="image/*" multiple aria-describedby="fnote"><p id="fnote">Pick them all at once or a few at a time. Big phone pictures are fine. We make them smaller for you.</p><p id="fcount" role="status"></p><ul id="fprev"></ul></div>
<div class="w plain" id="plain">'''+"".join(f'<label>Photo {i}<input type="file" name="photo-{i}" accept="image/*"></label>' for i in range(1,11))+'''</div>
<label class="w tick"><input type="checkbox" name="photo-permission" value="yes" required><span>These pictures and this video are mine, or I have permission to use them, and you may show them on my page.</span></label>
<p class="w" id="perr" role="alert" hidden></p><p class="w"><button class="btn" type="submit" id="fsend">Send it in</button></p><p class="w">Nothing goes on the site until we have looked at it. Sending this form does not cost anything, and we do not ask for a card. You will hear from us within two business days. See our <a href="/privacy/">privacy page</a>.</p></form></section>'''
urls.append(page("featured/index.html","Get a Featured Page | Dominion Local Business Directory","Your own page with ten photos, a video and a message form. $19 a month or $149 a year. The first ten businesses get three months free.","Get a featured page","Your own page in the directory, with your photos, your video and a way for people to write to you. The first ten are free for three months.","shop-window",
 '<section class="two top"><div><h2>What goes on it</h2><ul class="ticks"><li>Your logo and up to ten photos</li><li>Your video from YouTube or Facebook</li><li>What you do, in plain words</li><li>A special offer, if you have one</li><li>Your website and social media links</li><li>A form so customers can send you a message</li></ul><p>We build the page for you. You will hear from us within two business days.</p></div><div><h2>See one first</h2><p>These two pages belong to the man who runs this directory, so you can see what yours could look like.</p><p class="stores"><a class="btn" href="/listing/dominion-tee-co/">Dominion Tee Co</a><a class="btn" href="/listing/dominion-book-co/">Dominion Book Co</a></p><p>Just want the free listing? <a href="/claim.html">Add your business free</a>.</p></div></section>'+ff+PLANS+two("shop-shelves","Who a featured page suits",'<p>It fits a business people like to see before they call: a bakery, a florist, a salon, a wood shop, a place to eat or a crew with before and after photos.</p><p>If a phone number and hours are all your customers need, the free listing does that job for $0.</p>')+two("shop-counter","How it works",'<p>Send the form. You hear from us within two business days. We build the page, check it and send you the link when it is up.</p><p>Nothing is charged when you send the form. If you keep the page after a free start, you pick monthly or yearly.</p>',True),
 [("How many photos can I send?","Up to ten, plus your logo."),("Can I upload a video file?","Not on this form. Put the video on YouTube or Facebook first, then paste the link. Our form is too small for most video files."),("How much does a featured page cost?","It is $19 a month or $149 a year. The first ten businesses get their page free for three months, and no card is needed to start."),("What happens after three months?","We write and ask if you want to keep the page. If you do, you pick monthly or yearly. If you do not, your page comes down and your free listing stays."),("When does my page go up?","You will hear from us within two business days. We build the page, check it, and send you the link when it is up."),("Do I have to have a website?","No. Your page can be the place you send people.")],cta=False,crumb=[("Get a featured page","")]))
urls.append(page("privacy/index.html","Privacy | Dominion Local Business Directory","What we collect when you send a form on this directory, how we use it, and how to have it removed.","Privacy","What we collect and what we do with it.","main-street-sunset",
 '<section><h2>When you send a form</h2><p>We keep the name, email, phone number and business details you type in. We use them to add, fix or remove a listing and to write back to you about it. If you ask for a free website sample, Dominion Web Design Pro uses them to make it. The same man runs both. We do not sell them. The public listing shows only the business details, never your personal name or email unless you ask for that.</p><h2>When you send pictures or a message</h2><p>We show a logo or photo on your listing only after we have looked at it, and only if you ticked the permission box. If you write to a business through its featured page, we use your message to get you an answer from that business.</p></section>'+two("owner-laptop","When you visit",'<p>We use Google Analytics to count visits and see which pages people read. If you choose Spanish, Google Translate loads to translate the page. Both may set cookies in your browser.</p><p>Our website host, Netlify, stores the forms for us.</p>')+two("shop-window","Having something removed",'<p>Use the <a href="/claim.html">form</a>, choose Take my listing off, and tell us what to remove.</p>',True),cta=False,crumb=[("Privacy","")]))
for P in PREMIUM:
    s=P["slug"]; gk=P.get("gk",""); full=lambda u:u if u.startswith("http") else P["site"]+u
    soc="".join(f'<a class="soc" style="background:{SOC[k][0]}" href="{u}" target="_blank" rel="noopener" aria-label="{P["name"]} on {n}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">{SOC[k][1]}</svg></a>' for k,n,u in P["social"])
    top=f'<p class="idrow"><img src="{P["logou"]}" alt="{P["name"]} logo" width="84" height="84"><span class="flag">Featured</span></p>'
    v=P["video"]; vid=(f'<video controls preload="none" playsinline poster="/images/w/{s}-video-1200.webp" width="1280" height="720"><source src="/video/{s}.mp4" type="video/mp4"></video>' if "file" in v else f'<button class="yt" type="button" data-yt="{v["yt"]}" aria-label="Play the video: {v["h"]}">{img(s+"-video")}<span class="play" aria-hidden="true"></span></button>')
    if "file" in v and DIM[s+"-video"][0]<1200: vid=vid.replace("-video-1200.webp","-video-800.webp" if DIM[s+"-video"][0]>=800 else "-video-480.webp")
    o=P["offer"]
    def shot(i,a):
        b=f'<button type="button" data-full="/images/{s}-{gk}{i:02}.jpg" aria-label="See bigger: {e(a)}">{img(f"{s}-{gk}{i:02}")}</button>'
        if "buy" not in P: return b
        t,*ids=P["buy"][i-1]
        return f'<div class="bk">{b}<h3>{e(t)}</h3><p>'+"".join(f'<a class="btn" href="https://www.amazon.com/dp/{x}" target="_blank" rel="noopener" aria-label="Buy {e(t)} on Amazon, {n}">{n}</a>' for n,x in zip(("Kindle","Paperback","Hardcover"),ids) if x)+'</p></div>'
    gal="".join(shot(i,a) for i,(f,a) in enumerate(P["gallery"],1))
    st=P.get("stores"); stores=f'<section id="stores"><h2>{e(st[0])}</h2><p>{e(st[1])}</p><p class="stores">'+"".join(f'<a class="btn" href="{full(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n,u in st[2])+'</p></section>\n' if st else ""
    pr=P.get("pray"); pray=f'<section class="two vidrow" id="prayer"><div><h2>{e(pr["h"])}</h2>'+"".join(f"<p>{e(x)}</p>" for x in pr["p"])+f'<p><a class="btn" href="{pr["u"]}" target="_blank" rel="noopener">{e(pr["b"])}</a></p><p class="urgent"><b>{e(pr["s"])}</b></p></div><div>{img(s+"-prayer")}</div></section>\n' if pr else ""
    c3=f'<a class="btn" href="{P["cta3"][1]}" target="_blank" rel="noopener">{P["cta3"][0]}</a>' if "cta3" in P else ""
    body=f'''<section class="factrow"><dl>{"".join(f"<div><dt>{a}</dt><dd>{e(c)}</dd></div>" for a,c in P["facts"])}</dl></section>
<section class="two top"><div><h2>About {P["name"]}</h2>{"".join(f"<p>{e(x)}</p>" for x in P["about"])}<p class="own">{OWN}</p></div><aside class="offer"><p class="flag dark">Now</p><h2>{e(o[0])}</h2><p>{e(o[1])}</p><p><a class="btn" href="{full(o[3])}" target="_blank" rel="noopener">{e(o[2])}</a></p></aside></section>
{stores}<section class="navy" id="photos"><h2>{P.get("buyh","Photos")}</h2><p>{P.get("buyp","")} Tap a picture to see it bigger.</p><div class="gal {'tall' if 'book' in s else ''}">{gal}</div></section>
{pray}<section><h2>{P["whath"]}</h2><div class="what">{"".join(f'<a href="{full(u)}" target="_blank" rel="noopener"><b>{e(a)}</b><span>{e(c)}</span></a>' for a,c,u in P["what"])}</div></section>
<section class="two vidrow"><div><h2>{e(v["h"])}</h2><p>{e(v["p"])}</p><p class="socrow">{soc}</p></div><div>{vid}</div></section>
<section class="navy" id="form"><h2>Send {P["name"]} a message</h2><form name="listing-message" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="company-fax" class="form"><input type="hidden" name="form-name" value="listing-message"><input type="hidden" name="listing" value="{P["name"]}"><p class="hp"><label>Leave this empty <input name="company-fax" tabindex="-1" autocomplete="off"></label></p><label>Your name<input name="name" required autocomplete="name"></label><label>Email<input type="email" name="email" required autocomplete="email"></label><label class="w">{e(P["ask"])}<textarea name="message" rows="5" required></textarea></label><p class="w"><button class="btn" type="submit">Send message</button></p><p class="w">We use this only to answer you. See our <a href="/privacy/">privacy page</a>.</p></form></section>
<section class="two share"><div><h2>Share this page</h2><p>Know somebody who would like {P["name"]}? Send it to them.</p><p><button class="btn" type="button" id="share">Share or copy the link</button> <span id="shared" role="status"></span></p></div><div><h2>Want a page like this?</h2><p>Own a business in any state? The first ten featured pages are free for three months. No card needed.</p><p><a class="btn" href="/featured/">Get a featured page</a></p></div></section>
<dialog id="big"><button type="button" class="btn" id="bigx">Close</button><img alt=""></dialog>'''
    ld=[{"@context":"https://schema.org","@type":P["type"],"name":P["name"],"url":P["site"],"description":P["short"],"image":[f"{S}/images/{s}-{gk}{i:02}.jpg" for i in (1,2,3)],"logo":S+P["logou"],"address":{"@type":"PostalAddress","addressLocality":P["town"],"addressRegion":"TX","addressCountry":"US"},"sameAs":[u for _,_,u in P["social"]]}]
    urls.append(page(f"listing/{s}/index.html",P["title"],P["desc"],P["name"],f'{e(P["tag"])}</p><p class="btns"><a class="btn" href="{P["site"]}" target="_blank" rel="noopener">{P["cta"]}</a><a class="btn" href="{P["cta2"][1]}">{P["cta2"][0]}</a>{c3}<a class="btn ghost" href="#form">Send a message</a></p><p class="socrow">{soc}',s+"-cover",body,P["faq"],ld,cta=False,top=top,crumb=[("Texas","/texas/"),(P["name"],"")]))
page("thanks/index.html","Thank You | Dominion Local Business Directory","Your form was sent.","Thank you. We got it.","A person will read your form and write back to you by email within two business days.","shop-lights",'<section><h2>While you wait</h2><p><a href="/#listings">See who is on the list</a></p></section>',cta=False,noindex=True)
page("404.html","Page Not Found | Dominion Local Business Directory","That page is not here.","That page is not here","It may have been taken down when we rebuilt the directory.","pines-road",'<section><h2>Try one of these</h2><p><a href="/">Go to the directory</a> or <a href="/claim.html">add your business</a>.</p></section>',cta=False,noindex=True)
pd=lambda u:DATES[(u[len(S)+1:] or "")+("" if u.endswith(".html") else "index.html")]["d"]
open(R+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>{pd(u)}</lastmod></url>\n" for u in urls)+"</urlset>\n")
json.dump(DATES,open(DF,"w"),indent=0,sort_keys=True)
open(R+"/llms.txt","w").write(f"""# {NAME}

> {LINE}

Run by Maurice Johnson of Dominion Digital Group in East Texas. Businesses in all 50 states can join. The community pages open now are in Texas: {n} businesses in {len(TOWNS)} communities, last checked {CHECKED}.

## How listings are checked
Phone numbers, addresses and hours are read on each business's own website and dated. Nothing is copied from Google, Yelp or other directories. When an owner has no website, the details are confirmed with the owner. There are no star ratings or reviews, and a listing is not a recommendation.

## What it costs
- Free listing: $0, and it stays free. Name, town, phone, website, hours, a short description, a logo and one photo.
- Featured page: $19 a month or $149 a year. Its own page with a logo, up to ten photos, a video, social links, an offer and a message form. The first ten are free for three months, with no card needed.

## Contact
There is no public phone number or street address. Use the form at {S}/claim.html to add, fix or remove a listing.

## Main pages
- [All listings]({S}/): search by word, type of business or town
- [Texas]({S}/texas/): every open community
- [Add your business free]({S}/claim.html)
- [Get a featured page]({S}/featured/)
- [How we check each listing]({S}/how-we-check/)

## Community pages
"""+"".join(f"- [{nm}, Texas]({S}/{t}-tx/): "+", ".join(b["name"] for b in LISTINGS if b["town"]==t)+"\n" for t,nm in TOWNS.items())+"""
## Featured pages
"""+"".join(f"- [{P['name']}]({S}/listing/{P['slug']}/): {P['short']} Owned by Maurice Johnson, who also runs this directory.\n" for P in PREMIUM))
print(len(urls)+2,"pages",n,"listings")
