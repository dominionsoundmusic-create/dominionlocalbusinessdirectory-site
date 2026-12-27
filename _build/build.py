#!/usr/bin/env python3
"""Builds the directory into the repo root. Edit listings.py, then: python3 _build/build.py"""
import os,re,json,html,shutil,glob
from PIL import Image
from listings import *
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S="https://dominionlocalbusinessdirectory.com"
WDP="/home/claude/dominionwebdesignpro-site/dist/images/"
e=html.escape
slug=lambda s:re.sub(r"[^a-z0-9]+","-",s.lower().replace("'","")).strip("-")
SRC={"main-street-derrick":WDP+"heroes/kilgore-tx-hero.jpg","shop-lights":WDP+"heroes/marshall-tx-hero.jpg","main-street-sunset":WDP+"cities/longview-tx.jpg","main-street-morning":WDP+"cities/gilmer-street.jpg","pines-road":WDP+"body/east-texas-pines.jpg","shop-window":WDP+"body/marshall-holiday-shopfront.jpg","owner-laptop":WDP+"cities/kilgore-business.jpg","brick-street":R+"/images/dir-06-og.jpg","oak-pasture":R+"/images/dir-07-texas.jpg"}
ALT={"main-street-derrick":"Small-town street with brick shops, a pickup and an old oil derrick","shop-lights":"Woman opening the door of a downtown shop with lights in the trees","main-street-sunset":"Small-town main street at sunset","main-street-morning":"Brick storefronts and parked cars on a sunny main street","pines-road":"Two-lane road through tall East Texas pines","shop-window":"Shop owner setting up a lighted store window in the evening","owner-laptop":"Business owner typing at a desk by a window","brick-street":"Brick storefronts with awnings along a quiet downtown street","oak-pasture":"Oak tree and fence in a Texas pasture at sunset"}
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
CSS=open(R+"/_build/site.css").read(); CSS=re.sub(r"\s*\n\s*","",re.sub(r"/\*.*?\*/","",CSS,flags=re.S))
GA=re.search(r"<script>\s*/\* GA4, delayed.*?</script>",open(R+"/_build/ga.html").read(),re.S).group(0)
JS=open(R+"/_build/site.js").read(); open(R+"/site.js","w").write(JS)
NAV=[("/#listings","All listings"),("/#towns","Towns"),("/how-we-check/","How we check"),("/claim.html","Add your business")]
def page(path,title,desc,h1,sub,hero,body,faqs=(),ld=(),cta=True,noindex=False):
    url=S+"/"+path.replace("index.html","")
    lds=list(ld)
    fh=""
    if faqs:
        lds.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
        fh='<section class="gold"><h2>Questions people ask</h2><div class="faqs">'+"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in faqs)+"</div></section>"
    assert len(title)<=62,(len(title),title); assert len(desc)<=160,(len(desc),desc)
    out=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{S}/images/{hero}.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" as="font" type="font/woff2" href="/fonts/inter-latin-var.woff2" crossorigin><link rel="preload" as="image" imagesrcset="{srcset(hero)}" imagesizes="100vw" fetchpriority="high">
<style>{CSS}</style>{"".join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False).replace("</","<\\/")+"</script>" for x in lds)}
{GA}</head><body><a class="skip" href="#main">Skip to the page</a>
<div class="quote notranslate" translate="no"><p>&ldquo;I believe the unbelievable, I receive the impossible, because it&rsquo;s doable.&rdquo; <b>&mdash; Jesse Duplantis</b></p></div>
<header><a href="/" class="logo notranslate" aria-label="Dominion Local Business Directory home"><img src="/images/dominion-logo.svg" alt="Dominion Local Business Directory" width="370" height="64"></a>
<nav id="nav" aria-label="Main">{"".join(f'<a href="{u}">{t}</a>' for u,t in NAV)}</nav>
<span class="lang notranslate" translate="no" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true" aria-label="English">EN</button><button type="button" data-lang="es" aria-pressed="false" aria-label="Espa&ntilde;ol">ES</button></span>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button></header>
<main id="main"><section class="hero">{img(hero,True)}<div><h1>{h1}</h1><p>{sub}</p>{'<p class="btns"><a class="btn" href="/claim.html">Add your business free</a><a class="btn ghost" href="/#listings">See the listings</a></p>' if cta else ''}</div></section>
<div class="listen" hidden><button type="button" id="listen">Listen to this page</button></div>
{body}{fh}</main>
<footer><p class="fl">{"".join(f'<a href="/{t}-tx/">{n}</a>' for t,n in TOWNS.items())}{"".join(f'<a href="{u}">{t}</a>' for u,t in NAV[2:])}<a href="/privacy/">Privacy</a></p>
<p>Dominion Local Business Directory is open to businesses in all 50 states. It is run by Maurice Johnson of Dominion Digital Group in East Texas. He also runs <a href="https://dominionwebdesignpro.com/">Dominion Web Design Pro</a>, which builds websites for small businesses. A listing here is not a recommendation or a review.</p>
<p>The quotation above is shared as an encouraging saying. Jesse Duplantis and Jesse Duplantis Ministries are not connected with this website in any way. They did not write, review or endorse it.</p>
<p>&copy; 2026 Dominion Local Business Directory</p></footer>
<div id="google_translate_element" hidden></div><script src="/site.js" defer></script></body></html>'''
    f=os.path.join(R,path); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w").write(out); return url
def card(b):
    ad=(b["street"]+", " if b["street"] else "")+TOWNS[b["town"]]+", TX"+(" "+b["zip"] if b["zip"] else "")
    tel=re.sub(r"\D","",b["phone"]); sl=slug(b["name"])
    return f'''<article class="card" id="{sl}" data-t="{b["town"]}" data-c="{e(b["cat"])}"><h3 class="notranslate">{e(b["name"])}</h3><div><p class="cat">{e(b["cat"])}</p><p>{e(b["desc"])}</p><dl><dt>Where</dt><dd class="notranslate">{e(ad)}</dd>{f"<dt>Hours</dt><dd>{e(b['hours'])}</dd>" if b["hours"] else ""}</dl><p class="act"><a class="btn" href="tel:+1{tel}">Call {b["phone"]}</a><a class="btn ghost2" href="{b["url"]}" target="_blank" rel="noopener">Visit website</a></p><p class="fix"><a href="/claim.html?business={sl}">Is this yours? Fix it or take it off</a></p></div></article>'''
def lb(b):
    a={"@type":"PostalAddress","addressLocality":TOWNS[b["town"]],"addressRegion":"TX","addressCountry":"US"}
    if b["street"]: a["streetAddress"]=b["street"]
    if b["zip"]: a["postalCode"]=b["zip"]
    return {"@type":"LocalBusiness","name":b["name"],"telephone":"+1-"+b["phone"],"url":b["url"],"address":a}
def two(k,h,ps,flip=False): return f'<section class="two{" flip" if flip else ""}"><div><h2>{h}</h2>{ps}</div><figure>{img(k)}</figure></section>'
urls=[]
cats=sorted({b["cat"] for b in LISTINGS}); n=len(LISTINGS)
HERO={"longview":"main-street-sunset","tyler":"brick-street","kilgore":"main-street-derrick","gilmer":"main-street-morning","marshall":"shop-lights"}
tc="".join(f'<a class="town" href="/{t}-tx/">{img(HERO[t])}<b>{nm}</b><span>{sum(b["town"]==t for b in LISTINGS)} businesses</span></a>' for t,nm in TOWNS.items())
search=f'''<form class="search" id="search" role="search" hidden><label>What are you looking for?<input id="q" type="search" placeholder="Try flowers or brakes" autocomplete="off"></label><label>Type of business<select id="c"><option value="">All types</option>{"".join(f"<option>{e(c)}</option>" for c in cats)}</select></label><label>Town<select id="t"><option value="">All towns</option>{"".join(f'<option value="{t}">{nm}</option>' for t,nm in TOWNS.items())}</select></label></form><p id="count" role="status">{n} businesses</p>'''
steps='<ol class="steps"><li><b>Find it.</b> We look for a local business that has its own website.</li><li><b>Check it.</b> We copy the phone number and address from that website, and nowhere else.</li><li><b>Date it.</b> We write down the day we looked. If something changes, the owner can tell us.</li></ol>'
urls.append(page("index.html","Local Business Directory | Dominion","A free local business directory for all 50 states, built one checked business at a time. See the first Texas listings or add your business free.","Find a local business you can call today","A free directory open to businesses in all 50 states. We add them one at a time and check each one. The first 25 are in Texas, and more places are on the way.","main-street-derrick",
 f'<section id="listings"><h2>Find a local business</h2>{search}<div class="grid">{"".join(card(b) for b in LISTINGS)}</div><p id="none" hidden>Nothing matches yet. Try a different word, or <a href="/claim.html">tell us who we should add</a>.</p><p>Details last checked {CHECKED}. Hours can change on holidays, so call before you drive.</p></section>'
 +f'<section class="navy" id="towns"><h2>Browse by town: Texas</h2><p>These are the first five towns. Do you own a business somewhere else? <a href="/claim.html">Add it free</a> and help us open your town.</p><div class="towns">{tc}</div></section>'
 +f'<section><h2>How a business gets on this list</h2>{steps}<p><a href="/how-we-check/">Read how we check each listing</a></p></section>'
 +two("shop-window","Own a business? Any town, any state",'<p>A listing is free. Send us your business name, phone number, town, state and what you do, and we will check it and add it. You do not need a website to be listed.</p><p>There is nothing to buy, and we do not ask for a card.</p><p><a class="btn" href="/claim.html">Add your business free</a></p>')
 +two("pines-road","Starting small on purpose",'<p>This directory is for the whole country, and it began with 25 businesses in five Texas towns. We would rather have a short list you can trust than a long one full of wrong numbers. Each new town and state opens when we have real, checked businesses to put in it.</p>',True),
 [("Which places does the directory cover?","Businesses in all 50 states can join. The first listings are in Longview, Tyler, Kilgore, Gilmer and Marshall, Texas, and we add new places as we check businesses there."),("Does it cost anything to be listed?","No. A listing is free, and we do not ask for a card."),("How do you check the businesses?","We read the phone number, address and hours on the business's own website and write down the date we looked."),("Are these businesses recommended?","No. We confirm the contact details, not the quality of the work. Ask for references and compare prices before you hire anyone."),("My business is listed and I did not ask for it. What can I do?","Use the link on your listing to correct it or have it taken off. Either one is free.")],
 [{"@context":"https://schema.org","@type":"WebSite","name":"Dominion Local Business Directory","url":S+"/"}]))
INTRO={"longview":("Local businesses in Longview, Texas","Plumbers, a florist, a tree service, and heating and air, each with a phone number we checked.","Three of these five handle plumbing, and all three list emergency help day and night."),
"tyler":("Local businesses in Tyler, Texas","Auto repair shops, pest control and barbecue in Tyler, with hours and phone numbers we checked.","Three of the five are auto repair shops. Only one of them lists Saturday hours, so check before you drive over on a weekend."),
"kilgore":("Local businesses in Kilgore, Texas","Furniture repair, two auto shops, a florist and a downtown restaurant in Kilgore.","Kilgore grew up around the East Texas oil field, and oil derricks are still part of its downtown. These five cover everyday needs, from a chair that needs fixing to supper on Broadway."),
"gilmer":("Local businesses in Gilmer, Texas","Tires, plumbing, two florists and a winery in and around Gilmer.","Gilmer is the home of the East Texas Yamboree. Two of these businesses are flower shops, so call both if you need something quickly."),
"marshall":("Local businesses in Marshall, Texas","Heating and air, two florists and a downtown cafe in Marshall.","The two heating and air companies here both list help after hours. Marshall Floral Co. and The Blue Frog are on the same downtown street.")}
SEC={"longview":"owner-laptop","tyler":"oak-pasture","kilgore":"shop-window","gilmer":"pines-road","marshall":"owner-laptop"}; SEC2={"longview":"pines-road","tyler":"shop-window","kilgore":"oak-pasture","gilmer":"shop-window","marshall":"oak-pasture"}
for t,nm in TOWNS.items():
    bs=[b for b in LISTINGS if b["town"]==t]; h,s,i=INTRO[t]
    ol=[f'<a href="/{x}-tx/">{y}</a>' for x,y in TOWNS.items() if x!=t]; others=", ".join(ol[:-1])+" and "+ol[-1]
    q=[(f"Which {nm} businesses are on this list?",", ".join(b["name"] for b in bs[:-1])+" and "+bs[-1]["name"]+"."),(f"How do I add my {nm} business?","Fill out the free form on the Add your business page. We check the details before we post them."),("When was this page checked?",f"Every listing on this page was read against the business's own website on {CHECKED}.")]
    urls.append(page(f"{t}-tx/index.html",f"{nm}, TX Local Business Directory",f"{nm}, Texas businesses with phone numbers, addresses and hours checked on their own websites: "+{"longview":"plumbing, flowers and trees.","tyler":"auto repair, pests, barbecue.","kilgore":"repairs, flowers and food.","gilmer":"tires, plumbing and flowers.","marshall":"heating and air, flowers."}[t],h,s,HERO[t],
     f'<section><h2>{len(bs)} {nm} businesses</h2><p>{i}</p><div class="grid">{"".join(card(b) for b in bs)}</div><p>Details last checked {CHECKED}.</p></section>'
     +f'<section class="navy two"><div><h2>Know one we missed?</h2><p>We are adding {nm} businesses a few at a time. If you own one, send it in. It is free, and you do not need a website.</p><p><a class="btn" href="/claim.html">Add a {nm} business</a></p></div><figure>{img(SEC[t])}</figure></section>'
     +two(SEC2[t],"Look in a nearby town",f"<p>We also list businesses in {others}. Many of them travel, so it is worth asking whether they come to {nm}.</p>",True),
     q,[{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":k+1,"item":lb(b)} for k,b in enumerate(bs)]}]))
opt="".join(f"<option>{e(c)}</option>" for c in cats)
form=f'''<form name="free-listing" method="POST" action="/thanks/" data-netlify="true" netlify-honeypot="company-fax" class="form"><input type="hidden" name="form-name" value="free-listing"><p class="hp"><label>Leave this empty <input name="company-fax" tabindex="-1" autocomplete="off"></label></p>
<label>What do you need?<select name="request" id="request" required><option>Add my business (free)</option><option>Fix my listing</option><option>Take my listing off</option></select></label>
<label>Business name<input name="business" id="business" required autocomplete="organization"></label><label>Your name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label><label>Business phone<input type="tel" name="phone" required autocomplete="tel"></label>
<label>Town and state<input name="town" required placeholder="Atlanta, Georgia"></label><label>Type of business<select name="type" required><option value="">Choose one</option>{opt}<option>Something else</option></select></label>
<label class="w">Website or Facebook page, if you have one<input name="website" placeholder="www."></label>
<label class="w">What should we know?<textarea name="details" rows="5" placeholder="What you do, your hours, or what needs fixing"></textarea></label>
<p class="w"><button class="btn" type="submit">Send it</button></p><p class="w">We use this only to handle your listing and to write back to you about it. See our <a href="/privacy/">privacy page</a>.</p></form>'''
urls.append(page("claim.html","Add Your Business Free | Local Business Directory","Add your business to our local directory for free, in any state. You can also fix a listing or have one taken off. No card or website needed.","Add your business for free","Businesses in all 50 states are welcome. Send us the basics and we will check them and post your listing. You can also use this form to fix a listing or have it taken off.","shop-lights",
 f'<section class="navy" id="form"><h2>Tell us about your business</h2>{form}</section>'
 +two("owner-laptop","What happens next",'<p>A person reads every form. We check the phone number and town, write a short description and email you when it is posted. If something does not match, we ask you first.</p><p>If you want a listing taken off, tell us which one. You do not have to give a reason.</p>')
 +two("oak-pasture","What a free listing includes",'<ul><li>Your business name, town and phone number</li><li>Your address and hours, if you want them shown</li><li>A link to your website or Facebook page</li><li>A short, plain description of what you do</li></ul>',True),
 [("Is it really free?","Yes. We do not ask for a card, and there is no paid level to upgrade to."),("Do I need a website?","No. A working phone number and a town are enough."),("Can I ask you to remove my business?","Yes. Choose Take my listing off, and we will remove it.")],cta=False))
urls.append(page("how-we-check/index.html","How We Check Each Listing | Local Directory","See where our business details come from, what we check, what we do not check, and how owners can fix a listing or have it removed.","How we check each listing","Where the details come from, what we promise and what we do not.","main-street-morning",
 f'<section><h2>Where the details come from</h2><p>We start by looking for local businesses that have their own website. Then we open that website and read the phone number, address and hours there. We do not copy listings from Google, Yelp or other directories.</p>{steps}<p>For this first group, every website was opened on {CHECKED}. We left out businesses when the website was broken, had not been kept up, or showed two different phone numbers.</p></section>'
 +'<section class="navy two"><div><h2>What we do not check</h2><p>We do not test anyone\'s work, and we do not confirm licenses, insurance or prices. When a description says how long a company has been in business, that is what the company says about itself.</p><p>Before you hire someone, ask for proof of insurance, a written price and a couple of references.</p></div><figure>'+img("owner-laptop")+'</figure></section>'
 +two("pines-road","Who runs this",'<p>Maurice Johnson runs this directory from East Texas. He also builds websites through Dominion Web Design Pro. When a listed business is one of his website customers, the listing says so.</p><p>No business paid to be on this list.</p>',True),
 [("Did the businesses ask to be listed?","Not all of them. We started the list with public contact details. Any owner can fix or remove a listing for free."),("Do you post reviews?","No. We do not have reviews or star ratings."),("How do I report a wrong number?","Use the link at the bottom of any listing and tell us what is wrong.")]))
urls.append(page("privacy/index.html","Privacy | Dominion Local Business Directory","What we collect when you send a form on this directory, how we use it, and how to have it removed.","Privacy","What we collect and what we do with it.","main-street-sunset",
 '<section><h2>When you send a form</h2><p>We keep the name, email, phone number and business details you type in. We use them to add, fix or remove a listing and to write back to you about it. We do not sell them. The public listing shows only the business details, never your personal name or email unless you ask for that.</p><h2>When you visit</h2><p>We use Google Analytics to count visits and see which pages people read. If you choose Spanish, Google Translate loads to translate the page. Both may set cookies in your browser.</p><p>Our website host, Netlify, stores the forms for us.</p><h2>Having something removed</h2><p>Use the <a href="/claim.html">form</a>, choose Take my listing off, and tell us what to remove.</p></section>',cta=False))
page("thanks/index.html","Thank You | Dominion Local Business Directory","Your form was sent.","Thank you. We got it.","A person will read your form and write back to you by email.","shop-lights",'<section><h2>While you wait</h2><p><a href="/#listings">See who is on the list</a></p></section>',cta=False,noindex=True)
page("404.html","Page Not Found | Dominion Local Business Directory","That page is not here.","That page is not here","It may have been taken down when we rebuilt the directory.","pines-road",'<section><h2>Try one of these</h2><p><a href="/">Go to the directory</a> or <a href="/claim.html">add your business</a>.</p></section>',cta=False,noindex=True)
open(R+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{u}</loc><lastmod>2026-12-27</lastmod></url>\n" for u in urls)+"</urlset>\n")
print(len(urls)+2,"pages",n,"listings")
