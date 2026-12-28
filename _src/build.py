import re
# -*- coding: utf-8 -*-
import json, os, html, datetime, shutil
from content import *
from deep_services import SD
from deep_industries import ID
from cities import CITIES
from deep_extra import IND_EXTRA, SVC_EXTRA, IND_MORE
from eeat import wants_byline, byline, webpage_ld, EDITORIAL_SECTIONS
from kwmap import KW, BLURB, check as kw_check, markdown as kw_markdown
from links import autolink, sources_box, SERVICE_SOURCES, INDUSTRY_SOURCES, PAGE_SOURCES

import pathlib
HERE = pathlib.Path(__file__).resolve().parent
OUT = str(HERE / "_site")
TODAY = "2026-12-17"
TODAY_TXT = "December 17, 2026"
UPDATED_PAGES = {"/answering-service/", "/guides/answering-service-cost/"}
E = html.escape

# ---------- icons (lucide-style strokes) ----------
P = {
 "phone":'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "activity":'<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
 "headphones":'<path d="M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/>',
 "workflow":'<rect x="3" y="3" width="8" height="8" rx="2"/><path d="M7 11v4a2 2 0 0 0 2 2h4"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
 "barchart":'<path d="M3 3v18h18"/><path d="M8 17v-5M13 17V8M18 17v-3"/>',
 "shield":'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 "users":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "target":'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "award":'<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
 "clock":'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "globe":'<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 "heart":'<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
 "message":'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>',
 "dollar":'<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
 "usercheck":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m16 11 2 2 4-4"/>',
 "thumbsup":'<path d="M7 10v12M15 5.9 14 10h5.8a2 2 0 0 1 2 2.3l-1.4 8A2 2 0 0 1 18.4 22H7V10l4-8a3 3 0 0 1 4 3.9z"/>',
 "wind":'<path d="M17.7 7.7A2.5 2.5 0 1 1 19.5 12H2M9.6 4.6A2 2 0 1 1 11 8H2M12.6 19.4A2 2 0 1 0 14 16H2"/>',
 "key":'<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/>',
 "hammer":'<path d="m15 12-8.4 8.4a2.1 2.1 0 0 1-3-3L12 9M17.6 15 22 10.6M20 11.5l-1.9-1.9a2.4 2.4 0 0 1-.7-1.7V6.7l-2.3-2.3a5.9 5.9 0 0 0-4.1-1.7H9l.9.9a6.2 6.2 0 0 1 1.8 4.4V9l2 2h1.2c.6 0 1.2.3 1.7.7L18.5 13"/>',
 "droplets":'<path d="M7 16.3c2.2 0 4-1.8 4-4 0-1.2-.6-2.3-1.8-3.3S7.1 6.6 7 5.3c-.2 1.3-1 2.6-2.2 3.6S3 11.1 3 12.3c0 2.2 1.8 4 4 4z"/><path d="M12.6 6.6A11 11 0 0 0 14 3.5c.5 2.5 2 4.9 4 6.5s3 3.5 3 5.5a6.98 6.98 0 0 1-11.9 5"/>',
 "zap":'<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 "sparkles":'<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3z"/><path d="M5 3v4M3 5h4M19 17v4M17 19h4"/>',
 "leaf":'<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6C9.5 14.5 12 13 13 12"/>',
 "bug":'<path d="m8 2 1.9 1.9M14.1 3.9 16 2M9 7.1v-1a3 3 0 1 1 6 0v1"/><path d="M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6M12 20v-9M6.5 9C4.6 8.8 3 7.1 3 5M6 13H2M3 21c0-2.1 1.7-3.9 3.8-4M20.97 5c0 2.1-1.6 3.8-3.5 4M22 13h-4M17.2 17c2.1.1 3.8 1.9 3.8 4"/>',
 "flame":'<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.4-.5-2-1-3-1.1-2.1-.2-4 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.2.4-2.3 1-3.4.3 1.6 1.5 2.9 2.5 2.9z"/>',
 "garage":'<path d="M3 21V8l9-5 9 5v13"/><path d="M7 21v-9h10v9M7 15h10M7 18h10"/>',
 "home":'<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
 "stethoscope":'<path d="M4.8 2.3A.3.3 0 1 0 5 2H4a2 2 0 0 0-2 2v5a6 6 0 0 0 6 6 6 6 0 0 0 6-6V4a2 2 0 0 0-2-2h-1a.2.2 0 1 0 .3.3"/><path d="M8 15v1a6 6 0 0 0 6 6 6 6 0 0 0 6-6v-4"/><circle cx="20" cy="10" r="2"/>',
 "wrench":'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
 "star":'<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "mail":'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin":'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "check":'<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 "arrow":'<path d="M5 12h14M12 5l7 7-7 7"/>',
 "send":'<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
 "moon":'<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>',
 "calendar":'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "menu":'<path d="M4 6h16M4 12h16M4 18h16"/>',
 "chev":'<path d="m6 9 6 6 6-6"/>',
 "quote":'<path d="M3 21c3 0 7-1 7-8V5c0-1.3-.8-2-2-2H4c-1.3 0-2 .7-2 2v6c0 1.3.7 2 2 2 1 0 1 0 1 1v1c0 1-1 2-2 2s-1 0-1 1v3c0 1 0 1 1 1zM15 21c3 0 7-1 7-8V5c0-1.3-.8-2-2-2h-4c-1.3 0-2 .7-2 2v6c0 1.3.7 2 2 2h.8c0 2.3-.3 4-2.8 4v3c0 1 0 1 1 1z"/>',
 "book":'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
}
def I(name, cls=""):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{(" class=%s" % cls) if cls else ""}>{P[name]}</svg>'
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>'

NAV = [("Home","/"),("About","/about/"),("Services","/services/"),("Industries","/industries/"),("Pricing","/pricing/"),("Reviews","/reviews/"),("Guides","/guides/"),("FAQ","/faq/")]

ORG = {"@type":"Organization","@id":DOMAIN+"/#org","name":BRAND,"alternateName":["Top Dispatch CRM","TopNotch Dispatch Services"],
       "url":DOMAIN+"/","logo":{"@type":"ImageObject","url":DOMAIN+"/assets/logo.png","width":512,"height":512},
       "email":EMAIL,"telephone":PHONE_E164,"foundingDate":"2023",
       "description":"Dedicated remote receptionists, dispatchers and back-office assistants from the Philippines for US home service businesses.",
       "address":{"@type":"PostalAddress","addressLocality":"Beverly Hills","addressRegion":"CA","postalCode":"90212","addressCountry":"US"},
       "areaServed":{"@type":"Country","name":"United States"},
       "contactPoint":[{"@type":"ContactPoint","telephone":PHONE_E164,"email":EMAIL,"contactType":"sales","areaServed":"US","availableLanguage":["English"]}]}

def crumbs_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":DOMAIN+u} for i,(n,u) in enumerate(items)]}
def faq_ld(faqs):
    return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

def _trim(d):
    if len(d)<=158: return d
    cut=d[:155].rsplit(' ',1)[0].rstrip(',;:')
    return cut+'…'
def _apply_kw(path, title, desc, body):
    k = KW.get(path, {})
    title = k.get("title", title)
    desc = k.get("meta", desc)
    if k.get("h1"):
        a, b = k["h1"]
        body = re.sub(r'<h1>(.*?) <span class="(grad[^"]*)">(.*?)</span></h1>',
                      lambda m: f'<h1>{E(a)} <span class="{m.group(2)}">{E(b)}</span></h1>', body, count=1, flags=re.S)
    return title, desc, body

def page(path, title, desc, body, active=None, ld=None, crumbs=None, ogtype="website"):
    title, desc, body = _apply_kw(path, title, desc, body)
    url = DOMAIN + path
    desc = _trim(desc)
    if path == "/answering-service/":
        k2 = body.rfind('<section class="cta bg-navy">')
        loc = '<section class="section"><div class="wrap"><div class="head"><h2>Local Answering Service Pages</h2><p>City pages with local call patterns, service areas and weather planning.</p></div><div class="links">' + \
              "".join(f'<a href="/answering-service/{c["slug"]}/">Answering service in {c["city"]}, {c["state"]}</a>' for c in CITIES) + '</div></div></section>'
        body = body[:k2] + loc + body[k2:]
    if is_money(path) and 'data-lead' not in body:
        k = body.rfind('<section class="cta bg-navy">')
        qf = quick_form(path)
        body = body[:k] + qf + body[k:] if k != -1 else body + qf
    if BLURB.get(path):
        j = body.find("</section>")
        if j != -1:
            body = body[:j+10] + f'<section class="section-tight" style="padding:28px 0 0"><div class="wrap narrow prose"><p class="lead-in">{BLURB[path]}</p></div></section>' + body[j+10:]
    if wants_byline(path):
        i = body.find("</section>")
        if i != -1:
            body = body[:i+10] + byline(path) + body[i+10:]
    ld = (ld or []) + ([webpage_ld(DOMAIN, path, title, desc)] if wants_byline(path) or path.startswith("/guides/") else [])
    if path not in ("/privacy/", "/terms/", "/contact/", "/404/"):
        body = autolink(body, path)
        src = PAGE_SOURCES.get(path)
        if path.startswith("/services/") and path.count("/") == 3:
            src = SERVICE_SOURCES.get(path.split("/")[2])
        if path.startswith("/industries/") and path.count("/") == 3:
            src = INDUSTRY_SOURCES.get(path.split("/")[2])
        if src:
            box = sources_box(src, TODAY_TXT if (path.startswith("/industries/") and path.count("/")==3) or path in UPDATED_PAGES else "October 29, 2026")
            i = body.rfind('<section class="cta')
            body = body[:i] + box + body[i:] if i != -1 else body + box
    graph = [ORG, {"@type":"WebSite","@id":DOMAIN+"/#web","url":DOMAIN+"/","name":BRAND,"publisher":{"@id":DOMAIN+"/#org"},"inLanguage":"en-US"}]
    if crumbs: graph.append(crumbs_ld(crumbs))
    if ld: graph += ld
    ldjson = json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False).replace("</","<\\/")
    nav = "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if active==n else ""}>{n}</a></li>' for n,u in NAV)
    html_ = f'''<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="google-site-verification" content="hX7b4dmlxzmATHeXPHhP0rq8L0pAMrdk4tsRU7AzDHE">
<meta name="msvalidate.01" content="D0DC471B5E426897A5D5DD7769A22DEB">
<meta name="theme-color" content="#1b2350">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{DOMAIN}/assets/og.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/assets/logo-96.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="/assets/styles.css?v={ASSET_V}">
<script type="application/ld+json">{ldjson}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap nav">
  <a class="brand" href="/" aria-label="{BRAND} home"><img src="/assets/logo-96.png" alt="{BRAND} logo" width="40" height="40">{BRAND}</a>
  <nav aria-label="Main"><ul class="nav-links">{nav}</ul></nav>
  <div class="nav-cta"><a class="btn btn-sm" href="/contact/">Leave Details</a>
   <button class="menu-btn" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">{I("menu")}</button></div>
 </div>
 <div class="mobile-nav" id="mobile-nav"><ul>{nav}<li><a href="/contact/">Contact</a></li><li><a href="tel:{PHONE_E164}">Call {PHONE}</a></li></ul><a class="btn" href="/contact/">Leave Details</a></div>
</header>
<main id="main">
{body}
</main>
{footer()}
<div class="m-bar"><a href="tel:{PHONE_E164}">Call {PHONE}</a><a class="m-bar-cta" href="{'#quote' if is_money(path) else '/contact/'}">Get a Quote</a></div>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script>
<script defer src="/_vercel/insights/script.js"></script>
<script src="/assets/main.js?v={ASSET_V}" defer></script>
</body>
</html>'''
    d = OUT + path
    os.makedirs(d, exist_ok=True)
    fn = d + "index.html" if path.endswith("/") else d
    with open(fn, "w", encoding="utf-8") as f: f.write(html_)
    SITEMAP.append(path)

SITEMAP = []
import hashlib as _h
ASSET_V = _h.md5((open(str(HERE/'assets'/'main.js'),'rb').read()+open(str(HERE/'assets'/'styles.css'),'rb').read())).hexdigest()[:8]

def footer():
    svc = "".join(f'<li><a href="/services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    ind = "".join(f'<li><a href="/industries/{i["slug"]}/">{i["name"]}</a></li>' for i in INDUSTRIES[:10])
    return f'''<footer class="site-footer">
 <div class="wrap">
  <div class="foot">
   <div><img src="/assets/logo-96.png" alt="Top Dispatch logo" width="44" height="44" loading="lazy"><p>Professional virtual secretaries, receptionists and dispatchers for US home service businesses. Founded 2023.</p></div>
   <div><h2>Services</h2><ul><li><a href="/call-center-services/">Call center services</a></li><li><a href="/answering-service/">24/7 answering service</a></li>{svc}</ul></div>
   <div><h2>Industries</h2><ul>{ind}<li><a href="/industries/">All industries</a></li></ul><h2 style="margin-top:18px">Cities</h2><ul>{"".join(f'<li><a href="/answering-service/{c["slug"]}/">{c["city"]} answering service</a></li>' for c in CITIES)}</ul></div>
   <div><h2>Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/how-it-works/">How it works</a></li><li><a href="/why-the-philippines/">Why the Philippines</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/reviews/">Client reviews</a></li><li><a href="/guides/">Guides</a></li><li><a href="/faq/">FAQ</a></li><li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/contact/">Leave details</a></li></ul></div>
   <div><h2>Contact</h2><ul>
    <li class="contact-li">{I("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li class="contact-li">{I("phone")}<a href="tel:{PHONE_E164}">{PHONE}</a></li>
    <li class="contact-li">{I("pin")}<span>{STREET}</span></li>
    <li class="contact-li">{I("clock")}<span>24/7 support available</span></li></ul></div>
  </div>
  <div class="foot-bottom"><span>&copy; 2026 {BRAND}. All rights reserved.</span><nav aria-label="Legal"><a href="/privacy/">Privacy Policy</a><a href="/terms/">Terms of Service</a><a href="/sitemap.xml">Sitemap</a></nav></div>
 </div>
</footer>'''

# ---------- components ----------
def btn(label="Leave Details", href="/contact/", cls=""):
    return f'<a class="btn {cls}" href="{href}">{label} {I("arrow")}</a>'
def hero_sub(badge_icon, badge, h1a, h1b, lead, crumbs, amber=False, extra=""):
    cr = "".join(f'<li>{f"<a href=\"{u}\">{n}</a>" if i < len(crumbs)-1 else f"<span aria-current=\"page\">{n}</span>"}</li>' for i,(n,u) in enumerate(crumbs))
    g = "grad-amber" if amber else "grad"
    return f'''<section class="hero hero-sub"><div class="wrap">
<ol class="crumbs" aria-label="Breadcrumb">{cr}</ol>
<span class="badge{' badge-amber' if amber else ''}">{I(badge_icon)}{badge}</span>
<h1>{h1a} <span class="{g}">{h1b}</span></h1>
<p class="lead">{lead}</p>{extra}
</div></section>'''
def is_money(path):
    return path not in ("/privacy/","/terms/","/editorial-policy/","/contact/","/404/")

def quick_form(path):
    trade = ""
    for i in INDUSTRIES:
        if path == f'/industries/{i["slug"]}/': trade = i["name"]
    opts = "".join(f'<option{" selected" if i["name"]==trade else ""}>{i["name"]}</option>' for i in INDUSTRIES) + "<option>Other</option>"
    return f'''<section class="section quote-sec" id="quote"><div class="wrap split" style="align-items:center">
 <div class="prose"><span class="eyebrow">Free quote · reply within a few hours</span><h2>Get a Quote for Your Business</h2>
  <p>Tell us your trade and the hours you need covered. We reply with a flat monthly price and a matched receptionist you can interview before you commit.</p>
  <ul class="quote-points"><li>No setup fee, no long-term contract</li><li>Live in 48 to 72 hours</li><li>Prefer to talk? Call <a href="tel:{PHONE_E164}">{PHONE}</a></li></ul></div>
 <form class="form-card" data-lead data-endpoint="https://formsubmit.co/ajax/manmeetsingh0177@gmail.com" novalidate>
  <input type="hidden" name="_subject" value="New lead: Top Dispatch website (quick quote)"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="form" value="quick quote">
  <div class="field"><label for="q-name">Full Name</label><input id="q-name" name="name" autocomplete="name" placeholder="John Doe" required></div>
  <div class="form-row"><div class="field"><label for="q-phone">Phone</label><input id="q-phone" type="tel" name="phone" autocomplete="tel" placeholder="(555) 123-4567" required></div>
  <div class="field"><label for="q-email">Email</label><input id="q-email" type="email" name="email" autocomplete="email" placeholder="john@example.com" required></div></div>
  <div class="field"><label for="q-trade">Your Trade</label><select id="q-trade" name="trade"><option value="">Select your industry</option>{opts}</select></div>
  <div class="sr"><label for="q-hp">Leave blank</label><input id="q-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
  <button class="btn" type="submit">Get My Quote {I("send")}</button>
  <p class="form-status" role="status" aria-live="polite"></p>
 </form></div></section>'''

def cta(h, p, label="Leave Details"):
    return f'<section class="cta bg-navy"><div class="wrap"><h2>{h}</h2><p>{p}</p>{btn(label, cls="btn-lg")}</div></section>'
def stats(items):
    return '<section class="bg-navy"><div class="wrap stats">' + "".join(f'<div class="stat">{I(ic) if ic else ""}<b>{v}</b><span>{l}</span></div>' for ic,v,l in items) + '</div></section>'
def faq_block(faqs):
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}{I("chev")}</summary><div class="ans"><p>{a}</p></div></details>' for q,a in faqs) + '</div>'
def initials(n): return "".join(w[0] for w in n.split()[:2])
def review_card(r, hidden=False):
    n,role,t = r
    return f'''<article class="card review"{' aria-hidden="true"' if hidden else ''}>{I("quote","q")}<div class="stars" aria-label="5 out of 5 stars">{STAR*5}</div><blockquote>&ldquo;{E(t)}&rdquo;</blockquote><div class="who-row"><span class="avatar">{initials(n)}</span><div><b>{n}</b><span>{role}</span></div></div></article>'''
def checks(items, one=False):
    return f'<ul class="checks{" one" if one else ""}">' + "".join(f"<li>{I('check')}<span>{E(html.unescape(x))}</span></li>" for x in items) + "</ul>"
def answer_box(q, a, facts=None):
    f = ""
    if facts: f = '<div class="facts">' + "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v,l in facts) + "</div>"
    return f'<section class="section-tight"><div class="wrap"><div class="answer"><h2>{q}</h2><p>{a}</p>{f}</div></div></section>'
FACTS = [("1 dedicated person","Same receptionist daily"),("48–72 hours","Sign-up to first shift"),("Month to month","No setup fees"),("Your time zone","ET, CT, MT or PT")]

WHY_PH = [("message","t-cyan","Fluent English Speakers","Every receptionist passes English testing and is coached on US phone etiquette, so callers hear a clear, friendly voice, not a script."),
          ("globe","t-green","US Business Culture","Many of our people come from US-facing customer service roles and already know how American homeowners expect to be treated on the phone."),
          ("dollar","t-amber","Cost-Effective Solution","One flat monthly fee replaces local wages, payroll taxes, benefits, recruiting and cover for sick days."),
          ("clock","t-indigo","Your Timezone, Your Hours","Your receptionist works the Philippine night shift so they are live during your day in Eastern, Central, Mountain or Pacific time.")]
STEPS = [("usercheck","t-cyan","#3aa6c9","Sign Up & Tell Us Your Needs","Tell us your trade, the hours you need covered and what you want handled. The form takes a few minutes."),
         ("users","t-violet","#7c6ef0","Get Matched With Your Secretary","We shortlist people who have already worked in your trade. You talk to them first and pick the one you want."),
         ("thumbsup","t-green","#3fae6e","Start Growing Your Business","We load your scripts, prices and service area, test call forwarding, and your receptionist starts taking calls.")]
def steps_block():
    return '<div class="grid g3 steps">' + "".join(f'<div class="card step {t}" style="--a:{c}"><span class="num">0{i+1}</span><div class="ic" style="margin:0 auto">{I(ic)}</div><h3>{h}</h3><p>{p}</p></div>' for i,(ic,t,c,h,p) in enumerate(STEPS)) + "</div>"
def why_block():
    return '<div class="grid g4">' + "".join(f'<div class="card center {t}"><div class="ic">{I(ic)}</div><h3 style="font-size:1rem">{h}</h3><p style="font-size:.84rem">{p}</p></div>' for ic,t,h,p in WHY_PH) + "</div>"
def svc_card(s):
    return f'<a class="card tint {s["tint"]}" href="/services/{s["slug"]}/"><div class="ic">{I(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">Learn more {I("arrow")}</span></a>'
def ind_tiles(items):
    return '<div class="grid g5">' + "".join(f'<a class="card tile {i["tint"]}" href="/industries/{i["slug"]}/"><span class="ic">{I(i["icon"])}</span>{i["name"]}</a>' for i in items) + "</div>"
def calc_block():
    return f'''<div class="calc" data-calc>
 <div class="card">
  <div class="field"><label for="c-missed">Calls you miss in a typical week</label><input id="c-missed" name="missed" type="number" min="0" value="10" inputmode="numeric"></div>
  <div class="field"><label for="c-rate">Share of those callers who would have booked (%)</label><input id="c-rate" name="rate" type="number" min="0" max="100" value="30" inputmode="numeric"></div>
  <div class="field" style="margin:0"><label for="c-value">Average job value ($)</label><input id="c-value" name="value" type="number" min="0" value="350" inputmode="numeric"></div>
  <p class="muted mt-s" style="font-size:.78rem;margin-bottom:0">The starting numbers are examples. Replace them with yours.</p>
 </div>
 <div class="card result" aria-live="polite"><span class="muted" style="font-size:.85rem">Revenue left on the table each month</span><b class="grad" data-out>$0</b><small>About <strong data-jobs>0</strong> jobs a month that rang and went elsewhere.</small></div>
</div>'''
def compare_table():
    rows = [("Who picks up","The same trained person every shift","Whichever agent in the pool is free","A software voice agent","Your employee"),
            ("How you pay","Flat monthly fee, part-time or full-time","Per minute or per call, plus overage","Monthly plan sized by call volume","Hourly wage plus payroll taxes and benefits"),
            ("Knows your business","Learns your service area, price book and technicians","Works from a script you supply","Works from the answers you load into it","Yes"),
            ("Dispatching","Assigns jobs, calls technicians, updates the customer","Usually takes a message or pages on-call","Can book a slot; can't sort a schedule clash","Yes"),
            ("Your software","Logs in to your job system as a user","Varies by provider and plan","Through integrations, where they exist","Yes"),
            ("Fits best","Shops with steady daily call volume","Low volume, overflow or message taking","After-hours overflow and simple bookings","Shops that need someone on site")]
    body = "".join(f'<tr><th scope="row">{r[0]}</th><td class="us">{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td></tr>' for r in rows)
    return f'''<div class="table-wrap"><table><caption>Four ways to cover a home service phone line</caption><thead><tr><th scope="col"></th><th scope="col" class="us">Top Dispatch dedicated receptionist</th><th scope="col">Shared answering service</th><th scope="col">AI receptionist</th><th scope="col">In-house hire</th></tr></thead><tbody>{body}</tbody></table></div>'''

HOME_FAQ = [
 ("What does Top Dispatch do?","Top Dispatch places dedicated remote receptionists and dispatchers from the Philippines with US home service businesses. Your receptionist answers calls in your company's name, books jobs, dispatches technicians, follows up on estimates and keeps your CRM up to date."),
 ("Do your secretaries speak fluent English?","Yes. Every secretary passes English proficiency testing before placement and is trained to work with American customers. You interview your candidate before they start, so you can judge for yourself."),
 ("How quickly can I get started?","Most clients are live within 48 to 72 hours of signing up. We match you with a secretary who has worked in your trade, brief them on your business and they start taking calls."),
 ("What industries do you specialize in?","Home services: HVAC, plumbing, electrical, locksmith, roofing, garage door, pest control, cleaning, landscaping, construction, security, chimney, air duct and medical spa businesses."),
 ("Can I choose my own secretary?","Yes. We put forward matched candidates and you interview them before committing. If you ever want a different person, we find a replacement."),
 ("What does the service include?","Call answering, appointment setting, dispatch coordination, cold calling, back-office admin, reporting and customer support. You choose the mix, and most clients start with the phones."),
 ("What are the working hours?","Your business hours, in your time zone. If you need early starts, evenings, weekends or overnight cover, we build the schedule around that."),
 ("Is there a minimum commitment?","No long-term contract. Service runs month to month with no setup fees. You can scale up, scale down or cancel with 30 days' notice."),
 ("How do you ensure quality?","Every secretary is vetted, English-tested and trained on your industry before placement. You get call summaries and reports, and a dedicated account manager reviews performance with you."),
]

# ================= HOME =================
def home():
    rev = REVIEWS
    track1 = "".join(review_card(r) for r in rev) + "".join(review_card(r, True) for r in rev)
    rev2 = rev[4:]+rev[:4]
    track2 = "".join(review_card(r) for r in rev2) + "".join(review_card(r, True) for r in rev2)
    body = f'''
<section class="hero"><div class="wrap">
 <span class="badge">{I("star")}Trusted by 975+ businesses across the US</span>
 <p class="hero-title"><span class="line">Scale Your</span><span class="line grad">Remote Team</span></p>
 <p class="lead">Dedicated receptionists and dispatchers, trained in the Philippines for US home service companies. They pick up your calls, run your schedule and clear your admin while you stay on the job.</p>
 <h1 class="tag">Virtual receptionists &amp; dispatchers for US home service businesses</h1>
 <div class="actions">{btn(cls="btn-lg")}<span class="phone">or call <a href="tel:{PHONE_E164}">{PHONE}</a></span></div>
</div></section>
{stats([("users","975+","Active Clients"),("target","5&#9733;","Client Satisfaction"),("award","2-5 yrs","Avg. Experience"),("clock","24/7","Support Available")])}

<section class="section"><div class="wrap split">
 <div class="prose">
  <span class="badge">{I("heart")}Our Story</span>
  <h2 class="mt-s">Who We Are</h2>
  <p><strong>Top Dispatch</strong> started in 2023 to fix a problem every small trade business knows: the phone rings while everyone is on a job, and the work goes to whoever answers first.</p>
  <p>We place one dedicated, trained person with each client. Our receptionists and dispatchers work from the Philippines and bring <strong>2 to 5 years of experience</strong> booking jobs, dispatching technicians, calling back estimates and keeping the books tidy for US companies.</p>
  <p>We only work with <strong>home service businesses</strong>, including HVAC, plumbing, electrical, roofing, locksmith and garage door companies, so your person learns your trade's calls instead of reading a generic script.</p>
 </div>
 <div class="grid g2">
  <div class="card card-sm t-cyan"><div class="ic ic-sm">{I("globe")}</div><h3>Based in Philippines</h3><p>Professional team with US business culture training</p></div>
  <div class="card card-sm t-green"><div class="ic ic-sm">{I("award")}</div><h3>2-5 Yrs Experience</h3><p>Every secretary is vetted and trained before placement</p></div>
  <div class="card card-sm t-violet"><div class="ic ic-sm">{I("users")}</div><h3>975+ Active Clients</h3><p>Growing network of satisfied US businesses</p></div>
  <div class="card card-sm t-rose"><div class="ic ic-sm">{I("heart")}</div><h3>Founded in 2023</h3><p>Built from scratch with passion for small business growth</p></div>
 </div>
</div></section>

<section class="section bg-3"><div class="wrap">
 <div class="head"><h2>What We Do</h2><p>Our virtual secretaries are trained across the most in-demand service roles for US home service businesses.</p></div>
 <div class="svc-grid">{"".join(svc_card(s) for s in SERVICES)}</div>
 <div class="links mt-l"><a href="/call-center-services/">Outsourced call center services</a><a href="/answering-service/">24/7 answering service</a><a href="/services/">All services</a></div>
</div></section>

<section class="section"><div class="wrap">
 <div class="head"><h2>Dedicated Receptionist vs. the Alternatives</h2><p>A virtual receptionist for a small business comes in four shapes. Here is how a dedicated Top Dispatch secretary compares with an answering service, an AI receptionist and a local hire.</p></div>
 {compare_table()}
 <p class="center muted mt-m" style="font-size:.88rem">Want the numbers? Read <a class="grad" href="/guides/answering-service-cost/">how much an answering service costs</a> and <a class="grad" href="/guides/ai-receptionist-vs-human-receptionist/">AI receptionist or a human one</a>.</p>
</div></section>

<section class="section bg-2"><div class="wrap">
 <div class="head"><h2>How It Works</h2><p>Get your virtual secretary up and running in 3 simple steps.</p></div>
 {steps_block()}
 <p class="center mt-l"><a class="more" href="/how-it-works/">See the full onboarding {I("arrow")}</a></p>
</div></section>

<section class="section bg-3"><div class="wrap">
 <div class="head"><h2>Why the Philippines?</h2><p>The world's leading destination for professional remote staffing.</p></div>
 {why_block()}
 <p class="center mt-l"><a class="more" href="/why-the-philippines/">Why our team is in the Philippines {I("arrow")}</a></p>
</div></section>

<section class="section"><div class="wrap">
 <div class="head"><h2>Industries We Serve</h2><p>Specialized experience across the most demanding home service sectors.</p></div>
 {ind_tiles([i for i in INDUSTRIES if i["slug"] in ("hvac-answering-service","locksmith-answering-service","contractor-answering-service","plumbing-answering-service","electrician-answering-service","cleaning-business-answering-service","landscaping-answering-service","pest-control-answering-service","security-alarm-answering-service","garage-door-answering-service")])}
 <p class="center mt-l"><a class="more" href="/industries/">See all 14 industries {I("arrow")}</a></p>
</div></section>

<section class="section bg-2"><div class="wrap">
 <div class="head"><h2>What Are Missed Calls Costing You?</h2><p>A caller who reaches voicemail often rings the next company on the list. Put in your own numbers and see what that adds up to each month.</p></div>
 {calc_block()}
</div></section>

<section class="section bg-navy"><div class="wrap">
 <div class="head"><h2>Simple, Transparent Pricing</h2><p>No contracts, no hidden fees. Flexible plans tailored to your needs.</p></div>
 <div class="price-box">
  {checks(["A dedicated, English-tested receptionist","2–5 years of home service experience","Part-time, full-time or after-hours cover","Live call answering and dispatch","Admin and CRM upkeep in quiet hours","Billed monthly, cancel with 30 days' notice"])}
  <p>Contact us to find the right plan for your business needs.</p>
  {btn()}
 </div>
</div></section>

<section class="section" aria-labelledby="rev-h"><div class="head wrap"><h2 id="rev-h">What Our Clients Say</h2><p>Real results from real businesses across the US.</p></div>
 <div class="marquee"><div class="track">{track1}</div></div>
 <div class="marquee rev"><div class="track">{track2}</div></div>
 <p class="center mt-l"><a class="more" href="/reviews/">Read all client reviews {I("arrow")}</a></p>
</section>

<section class="section bg-2"><div class="wrap">
 <div class="head"><h2>FAQ</h2><p>Everything you need to know before getting started.</p></div>
 {faq_block(HOME_FAQ)}
 <p class="center mt-l"><a class="more" href="/faq/">All frequently asked questions {I("arrow")}</a></p>
</div></section>
{cta("Ready to Grow Your Business?","Join 975+ businesses that trust Top Dispatch to manage their operations. Get started today with no contracts and no risk.")}
'''
    ld = [{"@type":"ProfessionalService","@id":DOMAIN+"/#service","name":BRAND,"url":DOMAIN+"/","image":DOMAIN+"/assets/og.png","logo":DOMAIN+"/assets/logo.png",
           "telephone":PHONE_E164,"email":EMAIL,"priceRange":"$$","address":ORG["address"],"areaServed":"US","parentOrganization":{"@id":DOMAIN+"/#org"},
           "openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"},
           "hasOfferCatalog":{"@type":"OfferCatalog","name":"Remote staffing services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"],"url":f'{DOMAIN}/services/{s["slug"]}/'}} for s in SERVICES]}},
          faq_ld(HOME_FAQ)]
    page("/", "Virtual Receptionists for Home Services | Top Dispatch",
         "Dedicated virtual secretaries from the Philippines for US home service businesses: call answering, dispatch, appointment setting and back office. Month to month, live in 48–72 hours.",
         body, "Home", ld)

# ================= SERVICES =================
def services_hub():
    rows = "".join(f'''<article class="card tint row-card {s["tint"]}"><div class="ic">{I(s["icon"])}</div><div style="flex:1"><h3><a href="/services/{s["slug"]}/">{s["name"]}</a></h3><p>{s["short"]}</p>{checks(s["includes"][:6])}<a class="more" href="/services/{s["slug"]}/">Explore {s["name"].lower()} {I("arrow")}</a></div></article>''' for s in SERVICES)
    body = hero_sub("sparkles","Everything You Need","Our","Services","Comprehensive virtual staffing solutions designed specifically for US home service businesses.",[("Home","/"),("Services","/services/")]) + \
      answer_box("What services does Top Dispatch offer?","Top Dispatch provides eight remote staffing services for US home service companies: virtual receptionist, dispatch coordination, after-hours answering, appointment setting, cold calling and lead generation, back-office management, reporting and analytics, and customer support. Each is delivered by one dedicated, trained secretary who works your hours inside your existing software.", FACTS) + \
      f'<section class="section-tight"><div class="wrap"><div class="links"><a href="/call-center-services/">Outsourced call center services</a><a href="/answering-service/">24/7 answering service</a></div></div></section><section class="section-tight"><div class="wrap stack">{rows}</div></section>' + \
      cta("Ready to Get Started?","Let us match you with the perfect virtual secretary for your business.")
    ld = [{"@type":"ItemList","name":"Top Dispatch services","itemListElement":[{"@type":"ListItem","position":i+1,"url":f'{DOMAIN}/services/{s["slug"]}/',"name":s["name"]} for i,s in enumerate(SERVICES)]}]
    page("/services/","Receptionist, Dispatch & Back-Office Services | Top Dispatch",
         "Virtual receptionist, dispatch, after-hours answering, appointment setting, cold calling, back-office, reporting and customer support services for US home service businesses.",
         body,"Services",ld,[("Home","/"),("Services","/services/")])

def service_page(s):
    path = f'/services/{s["slug"]}/'
    cr = [("Home","/"),("Services","/services/"),(s["name"],path)]
    log = "".join(f'<div class="log-item {s["tint"]}"><div><div class="k">{k}</div><div class="t">{t}</div></div><div><p>{c}</p><p class="out"><span class="pill{" b" if o.split(":")[0] in ("Dispatched","Updated","Scheduled","Sent","Listed","Prepared","Followed up") else ""}">{o.split(":")[0]}</span>{o.split(":",1)[1].strip()}</p></div></div>' for k,t,c,o in s["scenarios"])
    hw = "".join(f'<div class="card step {s["tint"]}" style="--a:var(--a)"><span class="num" style="color:#030616">0{i+1}</span><h3 style="margin-top:6px">{h}</h3><p>{p}</p></div>' for i,(h,p) in enumerate(s["how"]))
    others = [x for x in SERVICES if x["slug"]!=s["slug"]][:3]
    body = hero_sub(s["icon"], s["name"], s["h1a"], s["h1b"], s["lead"], cr, extra=f'<div class="actions">{btn("Get matched")}<span class="phone">or call <a href="tel:{PHONE_E164}">{PHONE}</a></span></div>') + \
      answer_box(s["q"], s["answer"], FACTS) + f'''
<section class="section"><div class="wrap split" style="align-items:start">
 <div class="prose"><h2>What's included</h2><p>Your {s["name"].lower()} specialist is one dedicated person who learns your business and works inside your tools. Typical tasks include:</p>{checks(s["includes"])}<div class="mt-m">{btn()}</div></div>
 <div><h2 style="font-size:1.5rem;margin-bottom:18px">A sample shift</h2><div class="log">{log}</div><p class="muted mt-s" style="font-size:.78rem">Illustrative examples of the call types a {s["name"].lower()} specialist handles.</p></div>
</div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>How {s["name"]} Works</h2><p>From sign-up to first shift in 48 to 72 hours for most clients.</p></div><div class="grid g3 steps">{hw}</div></div></section>
{svc_deep(s)}
{svc_extra(s)}
<section class="section"><div class="wrap"><div class="head"><h2>Built for Your Trade</h2><p>{s["name"]} for the home service industries we know best.</p></div>
 <div class="links">{"".join(f'<a href="/industries/{i["slug"]}/">{i["name"]}</a>' for i in INDUSTRIES)}</div></div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>{s["name"]} FAQ</h2><p>Straight answers to the questions owners ask most.</p></div>{faq_block(s["faqs"]+SD[s["slug"]]["extra_faqs"])}</div></section>
<section class="section"><div class="wrap"><div class="head"><h2>Pair It With</h2><p>Most clients combine two or three roles in one secretary's day.</p></div><div class="svc-grid">{"".join(svc_card(x) for x in others)}</div></div></section>
''' + cta(f"Get a Dedicated {s['name']} Specialist","Tell us what you need covered. You interview your match before they start, and most clients are live in 48 to 72 hours.")
    ld = [{"@type":"Service","@id":DOMAIN+path+"#service","name":s["name"],"serviceType":s["name"],"description":s["answer"],"url":DOMAIN+path,
           "provider":{"@id":DOMAIN+"/#org"},"areaServed":{"@type":"Country","name":"United States"},
           "audience":{"@type":"BusinessAudience","audienceType":"Home service businesses"},
           "offers":{"@type":"Offer","priceSpecification":{"@type":"PriceSpecification","priceCurrency":"USD","description":"Flat monthly fee based on hours and scope. No setup fees."},"availability":"https://schema.org/InStock"}},
          faq_ld(s["faqs"]+SD[s["slug"]]["extra_faqs"])]
    page(path, s["title"], s["meta"], body, "Services", ld, cr)


def svc_deep(s):
    d=SD[s["slug"]]
    why="".join(f"<p>{p}</p>" for p in d["why"][1])
    pb="".join(f'<div class="log-item {s["tint"]}"><div><div class="k">Step {k+1}</div></div><div><p><strong>{E(t)}</strong></p><p class="out">{E(x)}</p></div></div>' for k,(t,x) in enumerate(d["playbook"][2]))
    kp="".join(f'<tr><th scope="row">{E(m)}</th><td>{E(x)}</td></tr>' for m,x in d["kpis"])
    pf="".join(f'<div class="card {s["tint"]}"><h3 style="margin-top:0">{E(t)}</h3><p>{E(x)}</p></div>' for t,x in d["pitfalls"][1])
    return f"""<section class="section"><div class="narrow prose"><h2>{d["why"][0]}</h2>{why}</div></section>
<section class="section bg-2"><div class="wrap split" style="align-items:start">
 <div class="prose"><h2>{d["playbook"][0]}</h2><p>{d["playbook"][1]}</p><h3>What we need from you</h3>{checks(d["provide"],True)}</div>
 <div class="log">{pb}</div></div></section>
<section class="section"><div class="wrap"><div class="head"><h2>How We Measure {s["name"]}</h2><p>You see these numbers in your regular summary, so you can judge the service on results.</p></div>
 <div class="table-wrap" style="max-width:860px;margin:0 auto"><table style="min-width:520px"><thead><tr><th scope="col">Metric</th><th scope="col">What it tells you</th></tr></thead><tbody>{kp}</tbody></table></div></div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>{d["pitfalls"][0]}</h2></div><div class="grid g2">{pf}</div></div></section>"""

def ind_deep(i,label):
    d=ID[i["slug"]]
    why="".join(f"<p>{p}</p>" for p in d["why"])
    em="".join(f'<tr><th scope="row" style="white-space:normal">{E(t)}</th><td>{E(a)}</td></tr>' for t,a in d["emerg"])
    em_link=(f'<p class="mt-s">Only need cover for urgent calls? Our <a href="/answering-service/">emergency answering service</a> answers live around the clock and pages your on-call {lc(label)} tech under these rules.</p>' if i["slug"] in EMERG_TRADES else "")
    return f"""<section class="section bg-2"><div class="narrow prose"><h2>Why {label} Calls Need a Specialist</h2>{why}</div></section>
<section class="section"><div class="wrap split" style="align-items:start">
 <div class="prose"><h2>Intake Questions We Ask</h2><p>Your receptionist works from {art(label)} {lc(label)} intake script you approve. These are the questions most {lc(label)} owners start with:</p><ol>{"".join(f"<li>{E(q)}</li>" for q in d["intake"])}</ol></div>
 <div><h2 style="font-size:1.6rem;margin-bottom:16px">Sample Emergency Rules</h2><div class="table-wrap"><table style="min-width:420px"><thead><tr><th scope="col">When the caller reports</th><th scope="col">Your receptionist</th></tr></thead><tbody>{em}</tbody></table></div><p class="muted mt-s" style="font-size:.8rem">You set the final rules during onboarding. These are starting examples.</p>{em_link}
 <h3 class="mt-m" style="font-size:1.2rem">{d["season"][0]}</h3><p>{d["season"][1]}</p></div>
</div></section>"""

# ================= INDUSTRIES =================
def industries_hub():
    allind = INDUSTRIES
    cards = "".join(f'''<article class="card {i["tint"]}" style="display:flex;gap:16px"><div class="ic">{I(i["icon"])}</div><div><h3 style="margin:0 0 6px;font-size:1.15rem"><a href="/industries/{i["slug"]}/">{i["name"]}</a></h3><p style="font-size:.84rem;color:var(--muted)">{i["short"]}</p>{checks(i["calls"][:4])}<a class="more" href="/industries/{i["slug"]}/">{i["name"]} answering service {I("arrow")}</a></div></article>''' for i in allind)
    g = GENERAL
    cards += f'<article class="card {g["tint"]}" style="display:flex;gap:16px"><div class="ic">{I(g["icon"])}</div><div><h3 style="margin:0 0 6px;font-size:1.15rem">{g["name"]}</h3><p style="font-size:.84rem;color:var(--muted)">{g["short"]}</p>{checks(["Custom workflow adaptation","Industry-specific training","Flexible scheduling support","Dedicated account manager"])}</div></article>'
    body = hero_sub("wrench","Industry Expertise","Industries","We Serve","Specialized experience across the most demanding home service sectors. Our secretaries know your industry.",[("Home","/"),("Industries","/industries/")]) + \
      answer_box("Which industries does Top Dispatch serve?","Top Dispatch staffs remote receptionists and dispatchers for US home service trades: HVAC, plumbing, electrical, locksmith, roofing, garage door, pest control, cleaning, landscaping, construction and general contracting, security and alarm, chimney, air duct cleaning and medical spas. Each secretary is trained on the vocabulary and call types of the trade they support.") + \
      f'<section class="section-tight"><div class="wrap grid g2">{cards}</div></section>' + \
      cta("Don't See Your Industry?","We adapt to any home service business. Contact us and we'll tailor a solution for you.")
    ld = [{"@type":"ItemList","name":"Industries served","itemListElement":[{"@type":"ListItem","position":k+1,"url":f'{DOMAIN}/industries/{i["slug"]}/',"name":i["name"]+" answering service"} for k,i in enumerate(allind)]}]
    page("/industries/","Answering Service by Industry | Top Dispatch",
         "Dedicated remote receptionists for HVAC, plumbing, electrical, locksmith, roofing, garage door, pest control, cleaning, landscaping, contractors, security, chimney, air duct and med spas.",
         body,"Industries",ld,[("Home","/"),("Industries","/industries/")])

def lc(x): return x if x.isupper() else x.lower()
def art(x): return "an" if x[0].upper() in "AEIOU" or x.isupper() and x[0] in "HFLMNRSX" else "a"
IND_SVC = {
 "emergency": ["virtual-receptionist","dispatch","after-hours-answering"],
 "sales": ["virtual-receptionist","appointment-setting","customer-support"],
 "recurring": ["virtual-receptionist","appointment-setting","cold-calling"],
}
IND_KIND = {"roofing-answering-service":"sales","contractor-answering-service":"sales","cleaning-business-answering-service":"sales","landscaping-answering-service":"sales","medical-spa-answering-service":"sales",
 "pest-control-answering-service":"recurring","security-alarm-answering-service":"recurring","chimney-answering-service":"recurring","air-duct-cleaning-answering-service":"recurring"}
def ind_services(slug):
    keys = IND_SVC[IND_KIND.get(slug,"emergency")]
    return [x for k in keys for x in SERVICES if x["slug"]==k]
def svc_extra(s):
    secs = SVC_EXTRA.get(s["slug"])
    if not secs: return ""
    return '<section class="section"><div class="wrap narrow prose">' + "".join(f"<h2>{h}</h2>{c}" for h,c in secs) + '</div></section>'

def ind_extra(i, label):
    x = IND_EXTRA.get(i["slug"])
    if not x: return ""
    lines = "".join(f'<div class="log-item {i["tint"]}"><div><div class="k">{E(w)}</div></div><div><p>{E(t)}</p></div></div>' for w,t in x["script"])
    return (f'<section class="section"><div class="wrap split" style="align-items:start">'
            f'<div><h2>A Real {label} Call, Start to Finish</h2><p>An example of how a trained {lc(label)} receptionist handles a typical call. Names are illustrative; your script uses your company name, prices and rules.</p>'
            f'<div class="log mt-s">{lines}</div><p class="mt-s"><strong>Result:</strong> {E(x["outcome"])}</p></div>'
            f'<div class="prose"><h2>How to Choose a {label} Answering Service</h2><p>Before you sign with any provider, check that they can do these things for a {lc(label)} business:</p>{checks(x["choose"])}'
            f'<p>Compare costs in our <a href="/guides/answering-service-cost/">answering service cost guide</a>. For nights and weekends only, see our <a href="/services/after-hours-answering/">after hours answering service</a>.</p></div>'
            f'</div></section>') + (('<section class="section bg-2"><div class="wrap narrow prose">' + "".join(f"<h2>{h}</h2>{c}" for h,c in IND_MORE[i["slug"]]) + '</div></section>') if i["slug"] in IND_MORE else "")

def cost_faq(label):
    return (f"How much does {art(label)} {lc(label)} answering service cost?",
            f"Shared answering services usually bill per minute or per call, and a busy {lc(label)} season can push that bill up quickly. Top Dispatch charges one flat monthly fee for a dedicated receptionist trained on {lc(label)} calls, with no setup fee and no per-minute meter. See our answering service cost guide for typical market prices and worked examples.")
def industry_page(i):
    path = f'/industries/{i["slug"]}/'
    nm = i["name"]
    label = nm if nm!="Construction & Contractors" else "Contractor"
    cr = [("Home","/"),("Industries","/industries/"),(nm,path)]
    caller, asked, outcome = i["scen"]
    rel = [x for x in INDUSTRIES if x["slug"]!=i["slug"]][:5]
    body = hero_sub(i["icon"], f"{nm} Specialists", label, "Answering Service", i["lead"], cr, extra=f'<div class="actions">{btn("Get matched")}<span class="phone">or call <a href="tel:{PHONE_E164}">{PHONE}</a></span></div>') + \
      answer_box(f"What does {art(label)} {lc(label)} answering service do?", i["answer"], FACTS) + f'''
<section class="section"><div class="wrap split" style="align-items:start">
 <div class="prose"><h2>Calls We Handle for {label} Companies</h2><p>Your receptionist is trained on {lc(label)} call types before day one, so callers aren't explaining the basics.</p>{checks(i["calls"])}</div>
 <div class="card {i["tint"]}"><div class="ic">{I("phone")}</div><h3>Example call</h3>
  <div class="log mt-s"><div class="log-item {i["tint"]}"><div><div class="k">Caller</div></div><div><p>{caller}</p></div></div>
  <div class="log-item {i["tint"]}"><div><div class="k">Asked</div></div><div><p>{asked}</p></div></div>
  <div class="log-item {i["tint"]}"><div><div class="k">Outcome</div></div><div><p class="out" style="margin:0"><span class="pill">Handled</span>{outcome}</p></div></div></div>
  <p class="muted mt-s" style="font-size:.78rem;margin-bottom:0">Works inside the software you already run, including {i["software"]}.</p></div>
</div></section>
{ind_deep(i,label)}
{ind_extra(i,label)}
<section class="section bg-2"><div class="wrap"><div class="head"><h2>What Your {label} Secretary Takes Off Your Plate</h2><p>Start with the phones. Add dispatch, follow-ups and admin as you grow.</p></div><div class="svc-grid">{"".join(svc_card(s) for s in ind_services(i["slug"]))}</div><p class="center mt-l"><a class="more" href="/services/">All 8 services {I("arrow")}</a></p></div></section>
<section class="section"><div class="wrap"><div class="head"><h2>How It Works</h2><p>Live in 48 to 72 hours with a secretary who has worked in {lc(label)}.</p></div>{steps_block()}</div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>{label} Answering Service FAQ</h2><p>What {lc(label)} owners ask before they sign up.</p></div>{faq_block(i["faqs"]+ID[i["slug"]]["extra_faqs"]+[cost_faq(label)])}</div></section>
<section class="section-tight"><div class="wrap"><div class="head" style="margin-bottom:24px"><h2 style="font-size:1.6rem">Other Trades We Support</h2></div><div class="links">{"".join(f'<a href="/industries/{x["slug"]}/">{x["name"]}</a>' for x in rel)}{'' if i["slug"]=="contractor-answering-service" or any(x["slug"]=="contractor-answering-service" for x in rel) else '<a href="/industries/contractor-answering-service/">Construction answering service</a>'}<a href="/industries/">All industries</a></div><div class="head" style="margin:28px 0 16px"><h2 style="font-size:1.25rem">{i["name"]} Answering Service by City</h2></div><div class="links">{"".join(f'<a href="/answering-service/{c["slug"]}/">{i["name"]} answering service in {c["city"]}, {c["state"]}</a>' for c in CITIES)}</div></div></section>
''' + cta(f"Hand Over Your {label} Phones","We match you with a secretary who has worked in your trade. You interview them first.")
    ld = [{"@type":"Service","name":f"{label} answering service","serviceType":"Answering service and remote dispatch","description":i["answer"],"url":DOMAIN+path,
           "provider":{"@id":DOMAIN+"/#org"},"areaServed":{"@type":"Country","name":"United States"},
           "audience":{"@type":"BusinessAudience","audienceType":f"{label} businesses"}}, faq_ld(i["faqs"]+ID[i["slug"]]["extra_faqs"]+[cost_faq(label)])]
    page(path, i["title"], i["meta"], body, "Industries", ld, cr)

# ================= ABOUT =================
def about():
    vals = [("shield","t-cyan","Integrity","One flat monthly price, written down. No per-minute meter, setup fee or surprise overage."),
            ("star","t-amber","Excellence","People are screened, English-tested and trained on your trade's call types before they answer your line."),
            ("heart","t-rose","Partnership","Your receptionist works only for your business, so they act like part of your team, not an outside vendor."),
            ("zap","t-indigo","Speed","Most clients go live in 48 to 72 hours, with a daily check-in during the first week to tune the scripts.")]
    team = [("Alex Turner","Founder & CEO","Started Top Dispatch after struggling, as a home service owner, to find dependable phone and office help without the cost of a local hire."),
            ("Maria Reyes","Head of Operations","Has run remote teams serving US clients from the Philippines for eight years and oversees matching every new client with the right person."),
            ("James Kim","Director of Training","Built our trade-by-trade training, from HVAC intake questions to plumbing emergency scripts, so new hires are useful from their first call.")]
    cr=[("Home","/"),("About","/about/")]
    body = hero_sub("heart","Our Story","About","Top Dispatch","Dedicated receptionists and dispatchers for US home service companies, since 2023.",cr) + f'''
<section class="section"><div class="wrap split">
 <div class="prose"><h2>Who We Are</h2>
  <p><strong>Top Dispatch</strong> was set up in 2023 by people who had run the front office of a home service business and knew how many jobs were lost to an unanswered phone.</p>
  <p>Instead of a call center pool, we give each client one dedicated receptionist or dispatcher. Our team works from the Philippines, covers US business hours and averages <strong>2 to 5 years of experience</strong> in booking, dispatch, outbound follow-up and admin for American companies.</p>
  <p>We stay narrow on purpose: <strong>home services only</strong>. That focus is why our people know the difference between a no-heat call and a tune-up, or a burst pipe and a dripping tap.</p>
  <p>We are headquartered in Beverly Hills, California, and serve owners in every US time zone.</p></div>
 <div class="grid g2">
  <div class="card card-sm t-cyan"><div class="ic ic-sm">{I("globe")}</div><h3>Based in Philippines</h3><p>Professional team with deep US business culture training</p></div>
  <div class="card card-sm t-green"><div class="ic ic-sm">{I("award")}</div><h3>2-5 Yrs Experience</h3><p>Every secretary vetted and trained before placement</p></div>
  <div class="card card-sm t-violet"><div class="ic ic-sm">{I("users")}</div><h3>975+ Active Clients</h3><p>Growing network of satisfied US businesses</p></div>
  <div class="card card-sm t-rose"><div class="ic ic-sm">{I("clock")}</div><h3>Founded 2023</h3><p>Built from the ground up with passion for small business</p></div>
 </div></div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>Our Core Values</h2></div><div class="grid g4">{"".join(f'<div class="card center {t}"><div class="ic">{I(ic)}</div><h3>{h}</h3><p>{p}</p></div>' for ic,t,h,p in vals)}</div></div></section>
<section class="section"><div class="narrow prose">
 <h2>How We Work With Clients</h2>
 <p>Most outsourced phone services are built for volume: a large pool of agents answers many companies' lines from a generic script and bills by the minute. That model is fine for taking messages. It struggles when a caller needs a quote, a booked slot or a technician sent to a flooded basement.</p>
 <p>We built Top Dispatch the other way round. Each client gets one person who learns their business, works inside their own software and is measured on jobs booked, not minutes logged. If that person is out, a briefed backup covers the line so callers never notice.</p>
 <h3>What we do</h3>
 <ul><li>Inbound reception, booking and <a href="/services/dispatch/">dispatch</a></li><li><a href="/services/after-hours-answering/">After-hours and weekend coverage</a> with your emergency rules</li><li>Outbound follow-up, confirmations and reactivation calls</li><li>Back-office work such as invoicing support, inbox and CRM upkeep</li></ul>
 <h3>What we don't do</h3>
 <ul><li>Charge per minute or per call</li><li>Lock you into a long-term contract</li><li>Give clinical, legal or financial advice to your customers</li><li>Monitor alarm signals, which belongs with your licensed central station</li></ul>
 <h3>Where we are</h3>
 <p>Our company address is in Beverly Hills, California, and our receptionists work remotely from the Philippines on US hours. Read more about <a href="/why-the-philippines/">why our team is based in the Philippines</a>, or see <a href="/how-it-works/">how onboarding works</a>.</p>
</div></section>
<section class="section"><div class="wrap"><div class="head"><h2>Meet the Team</h2></div><div class="grid g3 team">{"".join(f'<div class="card center"><span class="avatar">{initials(n)}</span><h3>{n}</h3><div class="role">{r}</div><p>{p}</p></div>' for n,r,p in team)}</div></div></section>
''' + cta("Join Our Growing Family","975+ businesses already trust Top Dispatch. You're next.")
    ld=[{"@type":"AboutPage","url":DOMAIN+"/about/","name":"About Top Dispatch","about":{"@id":DOMAIN+"/#org"}}]+[{"@type":"Person","name":n,"jobTitle":r,"worksFor":{"@id":DOMAIN+"/#org"}} for n,r,_ in team]
    page("/about/","About Top Dispatch | Remote Staffing for Home Service Businesses",
         "Founded in 2023, Top Dispatch places trained virtual secretaries from the Philippines with US home service businesses. Meet the team and our values.",body,"About",ld,cr)

# ================= REVIEWS =================
def reviews():
    cr=[("Home","/"),("Reviews","/reviews/")]
    body = hero_sub("star","Real Results, Real Businesses","Client","Reviews","Don't take our word for it. Hear directly from the business owners who trust us every day.",cr,amber=True) + \
      stats([("", "975+","Happy Clients"),("","5.0&#9733;","Average Rating"),("","97%","Retention Rate"),("","48h","Avg. Onboarding Time")]) + \
      f'<section class="section"><div class="wrap grid g3">{"".join(review_card(r) for r in REVIEWS)}</div></section>' + \
      cta("Be Our Next Success Story","Join 975+ businesses that transformed their operations with Top Dispatch.")
    page("/reviews/","Top Dispatch Reviews | What Home Service Owners Say",
         "Reviews from HVAC, plumbing, roofing, locksmith, cleaning and pest control owners who use a Top Dispatch virtual secretary. 975+ clients, 97% retention.",body,"Reviews",None,cr)

# ================= FAQ =================
FAQ_GROUPS = [
 ("Getting Started",[HOME_FAQ[2],HOME_FAQ[4],HOME_FAQ[7],
   ("What do you need from me to start?","A short intake form, your greeting and call script, your price sheet, your service area, and user logins to your phone system and job software. We guide you through each item."),
   ("Can I try before committing long term?","Yes. Service is month to month, so your first month works as a trial with 30 days' notice to cancel.")]),
 ("About Our Team",[HOME_FAQ[1],HOME_FAQ[3],HOME_FAQ[8],
   ("Why are your secretaries in the Philippines?","The Philippines has a large, experienced English-speaking workforce that already works US hours. See <a href=\"/why-the-philippines/\">why the Philippines</a>."),
   ("Is it the same person every day?","Yes. You get one dedicated secretary, not a rotating pool. A briefed backup covers sick days and leave.")]),
 ("Services & Billing",[HOME_FAQ[5],HOME_FAQ[6],
   ("How does billing work?","You pay a flat monthly fee based on the hours and scope you need, billed monthly. There are no setup fees, per-minute charges or long-term contracts. See <a href=\"/pricing/\">pricing</a>."),
   ("Do you charge per call or per minute?","No. Unlike many answering services, Top Dispatch charges a flat monthly fee for a dedicated person."),
   ("Which software can my secretary use?","ServiceTitan, Housecall Pro, Jobber, FieldEdge, Workiz, QuickBooks, Google Workspace, Microsoft 365 and most common CRMs and phone systems.")]),
 ("Security & Quality",[
   ("How is my customer data protected?","Your secretary uses their own login for each tool you share, with only the permissions the work needs. You can remove access at any time."),
   ("How do I know calls are handled well?","You get call summaries and regular reports, and you can review call recordings in your own phone system if it records calls."),
   ("What if I'm not happy with my secretary?","Tell us. We address it quickly, and if the fit isn't right we find a replacement.")]),
]
def faq_page():
    cr=[("Home","/"),("FAQ","/faq/")]
    groups = "".join(f'<div class="faq-group"><h2>{g}</h2>{faq_block(items)}</div>' for g,items in FAQ_GROUPS)
    allq = [x for _,items in FAQ_GROUPS for x in items]
    body = hero_sub("message","Common Questions","Frequently Asked","Questions","Everything you need to know before getting started. Can't find your answer? Contact us directly.",cr) + \
      f'<section class="section-tight"><div class="wrap">{groups}</div></section>' + cta("Still Have Questions?","Our team is happy to help. Reach out and we'll get back to you within the hour.")
    page("/faq/","FAQ: Virtual Receptionist & Dispatch Service | Top Dispatch",
         "Answers on getting started, English fluency, hours, software, billing, contracts and quality for Top Dispatch virtual secretaries.",body,"FAQ",[faq_ld([(q,a.replace('<a href="/why-the-philippines/">why the Philippines</a>','why the Philippines').replace('<a href="/pricing/">pricing</a>','pricing')) for q,a in allq])],cr)

# ================= CONTACT =================
def contact():
    cr=[("Home","/"),("Contact","/contact/")]
    trades = "".join(f'<option>{i["name"]}</option>' for i in INDUSTRIES) + "<option>Other</option>"
    body = f'''<section class="hero hero-sub" style="padding-bottom:30px"><div class="wrap"><ol class="crumbs" aria-label="Breadcrumb"><li><a href="/">Home</a></li><li><span aria-current="page">Contact</span></li></ol>
<h1>Let's Talk Business</h1><p class="lead">Leave your details below and our team will get in touch to show you how Top Dispatch can transform your operations.</p></div></section>
<section class="section-tight" style="padding-bottom:96px"><div class="wrap split" style="align-items:start">
 <div class="stack">
  <div class="card" style="padding:28px"><h2 style="font-size:1.35rem">Why Partner With Us?</h2>
   <div class="feature t-cyan"><span class="ic ic-sm">{I("users")}</span><div><b>Dedicated Professionals</b><p>Fluent English speakers with 2–5 years of US home service experience, ready to integrate into your team.</p></div></div>
   <div class="feature t-blue"><span class="ic ic-sm">{I("shield")}</span><div><b>Reliable &amp; Secure</b><p>We handle your calls, scheduling and CRM with professionalism, care and data security.</p></div></div>
   <div class="feature t-indigo"><span class="ic ic-sm">{I("star")}</span><div><b>Trusted by 150+ Companies</b><p>From HVAC to locksmiths, businesses across the US rely on Top Dispatch to scale.</p></div></div>
  </div>
  <div class="grid g2">
   <a class="card center t-cyan" href="mailto:{EMAIL}"><span class="ic ic-round">{I("mail")}</span><h3 style="font-size:1rem">Email Us</h3><p style="font-size:.8rem">{EMAIL}</p></a>
   <a class="card center t-blue" href="tel:{PHONE_E164}"><span class="ic ic-round">{I("phone")}</span><h3 style="font-size:1rem">Call Us</h3><p style="font-size:.8rem">{PHONE} · 24/7</p></a>
  </div>
 </div>
 <form class="form-card" data-lead data-endpoint="https://formsubmit.co/ajax/manmeetsingh0177@gmail.com" novalidate>
  <input type="hidden" name="_subject" value="New lead: Top Dispatch website"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
  <h2>Leave Your Details</h2><p class="sub">Fill out the form and our team will get back to you within a few hours.</p>
  <div class="field"><label for="f-name">Full Name</label><input id="f-name" name="name" autocomplete="name" placeholder="John Doe" required></div>
  <div class="form-row"><div class="field"><label for="f-email">Email Address</label><input id="f-email" type="email" name="email" autocomplete="email" placeholder="john@example.com" required></div>
  <div class="field"><label for="f-phone">Phone Number</label><input id="f-phone" type="tel" name="phone" autocomplete="tel" placeholder="(555) 123-4567" required></div></div>
  <div class="field"><label for="f-trade">Your Trade</label><select id="f-trade" name="trade"><option value="">Select your industry</option>{trades}</select></div>
  <div class="field"><label for="f-msg">How can we help?</label><textarea id="f-msg" name="message" placeholder="Tell us a bit about your business and what you're looking for..."></textarea></div>
  <div class="sr"><label for="f-hp">Leave blank</label><input id="f-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
  <button class="btn" type="submit">Send Details {I("send")}</button>
  <p class="form-status" role="status" aria-live="polite"></p>
  <p class="form-note">By sending, you agree to be contacted about Top Dispatch services. See our <a href="/privacy/" style="text-decoration:underline">privacy policy</a>.</p>
 </form>
</div></section>'''
    ld=[{"@type":"ContactPage","url":DOMAIN+"/contact/","name":"Contact Top Dispatch","about":{"@id":DOMAIN+"/#org"}}]
    page("/contact/","Contact Top Dispatch | Get Matched With a Virtual Receptionist",
         "Leave your details and get matched with a dedicated virtual receptionist or dispatcher for your home service business. Call (833) 505-4136.",body,None,ld,cr)

# ================= PRICING =================
MARKET_TABLE = """<div class="table-wrap"><table style="min-width:640px"><caption>Typical US phone-coverage costs, reviewed late 2026</caption><thead><tr><th scope="col">Option</th><th scope="col">How it is priced</th><th scope="col">Typical cost</th></tr></thead><tbody>
<tr><th scope="row">In-house receptionist</th><td>Hourly wage plus payroll taxes, benefits, training and sick/holiday cover</td><td>Median wage $18.27/hour, about $38,010/year before employer costs (<a href="https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm" rel="noopener" target="_blank">BLS, May 2025</a>)</td></tr>
<tr><th scope="row">Live answering service</th><td>Minute bundles or per call, with overage when you go over</td><td>About $99 to $395 a month for 50 to 100 minutes; roughly $1.95 to $5.00 a minute inside a bundle, $8.50 to $11.50 per call (<a href="https://www.oncehub.com/blog/answering-service-cost" rel="noopener" target="_blank">OnceHub, Dec 2026</a>)</td></tr>
<tr><th scope="row">Virtual receptionist service</th><td>Minute or call bundles that include booking and transfers</td><td>About $130 to $350 a month to start; commonly $400 to $1,200+ at 100 to 200 calls</td></tr>
<tr><th scope="row">AI receptionist</th><td>Monthly plan sized by minutes or calls</td><td>About $25 to $300 a month; roughly $0.07 to $0.29 a minute or $0.70 to $3.00 a call</td></tr>
<tr class="us"><th scope="row" class="us">Top Dispatch dedicated receptionist</th><td class="us">Flat monthly fee for a dedicated person's hours, no per-minute charges</td><td class="us"><a href="/contact/">Quote</a> based on hours and tasks</td></tr>
</tbody></table></div><p class="muted mt-s" style="font-size:.78rem">Market ranges reflect published provider pricing we reviewed in late 2026 and change often. Check current pricing with each provider.</p>"""

def pricing():
    cr=[("Home","/"),("Pricing","/pricing/")]
    plans = [("Part-Time","For owner-operators who need the busiest hours covered.","Up to 4–6 hours a day",["Dedicated secretary","Call answering &amp; booking","CRM updates","Monthly billing"],False),
             ("Full-Time","For shops with steady daily call volume.","8 hours a day, your time zone",["Everything in Part-Time","Dispatch coordination","Estimate follow-ups","Back-office tasks in quiet hours"],True),
             ("Extended Coverage","For 24/7 trades and multi-truck teams.","Evenings, weekends or overnight",["Everything in Full-Time","After-hours emergency dispatch","On-call paging","Multi-person scheduling"],False)]
    pc = "".join(f'<div class="card plan{" featured" if f else ""}"><h3>{n}</h3><div class="who">{h}</div><p>{d}</p>{checks(items,True)}<a class="btn{"" if f else " btn-ghost"}" href="/contact/">Get a quote {I("arrow")}</a></div>' for n,d,h,items,f in plans)
    pf = [("How much does a virtual receptionist cost?","Top Dispatch charges a flat monthly fee based on the hours you need and the work involved, with no setup fees. Tell us what you want covered and we send a quote, usually the same day."),
          ("Are there per-minute or per-call charges?","No. You pay for a dedicated person's hours, not for each call or minute."),
          ("Is there a contract?","No long-term contract. Service is month to month and you can scale up, scale down or cancel with 30 days' notice."),
          ("What affects the price?","Hours per day, shift timing (business hours versus overnight), and the mix of work such as reception, dispatch, outbound calling or back office."),
          ("How does this compare with hiring locally?","A remote secretary avoids payroll taxes, benefits, office space and recruiting time. Use the calculator on this page to see what missed calls are costing you today.")]
    body = hero_sub("dollar","No Contracts, No Hidden Fees","Simple,","Transparent Pricing","A flat monthly fee for a dedicated secretary. No setup fees, no per-minute meter, no long-term contract.",cr) + \
      answer_box("How does Top Dispatch pricing work?","Top Dispatch charges one flat monthly fee for a dedicated remote secretary, sized by the hours you need (part-time, full-time or extended coverage) and the type of work. There are no setup fees, no per-call or per-minute charges and no long-term contract: service is month to month with 30 days' notice.", FACTS) + f'''
<section class="section"><div class="wrap"><div class="head"><h2>Choose Your Coverage</h2><p>Every plan includes a dedicated, vetted secretary who works your hours.</p></div><div class="grid g3">{pc}</div></div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>What Phone Coverage Costs in the US</h2><p>How a dedicated receptionist compares with hiring locally, a shared answering service or an AI receptionist.</p></div>{MARKET_TABLE}</div></section>
<section class="section"><div class="wrap"><div class="head"><h2>What Are Missed Calls Costing You?</h2><p>Compare a flat monthly fee with the work going to voicemail today.</p></div>{calc_block()}</div></section>
<section class="section"><div class="wrap"><div class="head"><h2>How We Compare</h2></div>{compare_table()}</div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>Pricing FAQ</h2></div>{faq_block(pf)}</div></section>''' + cta("Get Your Custom Quote","Tell us the hours and tasks you need covered. We reply within a few hours.")
    page("/pricing/","Virtual Receptionist Pricing, No Contracts | Top Dispatch",
         "Flat monthly pricing for a dedicated virtual receptionist or dispatcher. Part-time, full-time or 24/7 coverage. No setup fees, no per-minute charges, month to month.",body,"Pricing",[faq_ld(pf)],cr)

# ================= HOW IT WORKS =================
def how():
    cr=[("Home","/"),("How It Works","/how-it-works/")]
    need = ["Your greeting and how you want calls answered","Your price sheet, fees and services you don't offer","Your service area by ZIP code or map","Technicians, skills and on-call rota","Logins for your phone system and job software","Emergency rules and escalation contacts"]
    hf=[("How long does onboarding take?","Most clients are live within 48 to 72 hours of signing up."),("Do I interview the candidate?","Yes. You interview your matched secretary before anything starts."),("How do calls reach my secretary?","Usually by forwarding your business line or adding your secretary to your phone system's ring group. Your number doesn't change."),("What happens in the first week?","Your secretary shadows your scripts, you review call summaries daily and we fine-tune the rules together.")]
    timeline = [("Day 0","Tell us what you need","Short intake form: trade, hours, tasks. Under five minutes."),("Day 1","Meet your match","We put forward secretaries with experience in your trade. You interview and choose."),("Day 2","Briefing &amp; access","We set up logins, load your scripts and price sheet, and test call forwarding."),("Day 3","First shift","Your secretary starts answering, booking and dispatching. You get a daily summary."),("Week 2+","Optimise","We review results with you and add tasks such as follow-ups or back office.")]
    tl = "".join(f'<div class="log-item t-cyan"><div><div class="k">{d}</div></div><div><p><strong>{h}</strong></p><p class="out">{p}</p></div></div>' for d,h,p in timeline)
    body = hero_sub("zap","48–72 Hours to Live","How It","Works","Three steps from sign-up to a dedicated secretary answering your phones.",cr) + \
      f'<section class="section"><div class="wrap">{steps_block()}</div></section>' + f'''
<section class="section bg-2"><div class="wrap split" style="align-items:start">
 <div><h2 style="margin-bottom:18px">Your Onboarding Timeline</h2><div class="log">{tl}</div></div>
 <div class="prose"><h2>What We Need From You</h2><p>Gather these before your briefing and your secretary sounds like part of the team from the first call.</p>{checks(need,True)}<div class="mt-m">{btn()}</div></div>
</div></section>
<section class="section"><div class="narrow prose">
 <h2>How We Match You With the Right Person</h2>
 <p>Matching is the step that decides whether the service works. We look at four things: the trade you are in, the work you want covered (reception, dispatch, outbound or admin), the hours you need, and the software you run. A plumbing company on ServiceTitan that needs evening cover gets a different shortlist from a cleaning company on Jobber that needs daytime booking.</p>
 <p>You then speak to the shortlisted candidates. Listen for the things your customers will notice: a clear voice, calm under pressure and good questions. If nobody fits, we go back to the shortlist.</p>
 <h2>Access, Security and Your Data</h2>
 <p>Your receptionist gets their own user login for each tool, with only the permissions the work needs. They never need your banking access or personal passwords, and you can remove access at any time. Most phone systems let you forward your existing number or add a user to a ring group, so your business number does not change.</p>
 <h2>After Go-Live</h2>
 <p>During the first week you get a daily call summary and a short check-in, which is when most scripts get tuned. After that, summaries move to the rhythm you prefer and we review results together each month: answer rate, jobs booked, callbacks and anything the receptionist has spotted. Many clients then add tasks such as <a href="/services/appointment-setting/">estimate follow-up</a> or <a href="/services/back-office-support/">back-office work</a> once the phones are running smoothly.</p>
</div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>Onboarding FAQ</h2></div>{faq_block(hf)}</div></section>''' + cta("Ready to Get Started?","Tell us what you need and meet your match this week.")
    ld=[{"@type":"HowTo","name":"How to get a Top Dispatch virtual secretary","totalTime":"P3D","step":[{"@type":"HowToStep","position":k+1,"name":h,"text":p} for k,(_,_,_,h,p) in enumerate(STEPS)]},faq_ld(hf)]
    page("/how-it-works/","How It Works: Get a Virtual Receptionist in 48–72 Hours | Top Dispatch",
         "Sign up, interview your matched secretary and hand over the phones. See the Top Dispatch onboarding timeline and what we need from you.",body,None,ld,cr)

# ================= WHY PHILIPPINES =================
def why():
    cr=[("Home","/"),("Why the Philippines","/why-the-philippines/")]
    wf=[("Is it safe to hire a virtual assistant from the Philippines?","Working through a managed provider like Top Dispatch means candidates are vetted, trained and supervised, with replacements if a fit isn't right, and access is limited to the tools you share."),
        ("Will a Filipino receptionist understand American customers?","Our secretaries are trained on US business culture, home service vocabulary and customer expectations, and you interview them before they start."),
        ("How do time zones work?","Manila is UTC+8, roughly 12 to 16 hours ahead of the mainland US. Your secretary works night shift there to cover your day here."),
        ("Is it cheaper than a local hire?","Usually, because there are no US payroll taxes, benefits, office costs or recruiting fees. You pay one flat monthly fee.")]
    body = hero_sub("globe","Remote Staffing Done Right","Why the","Philippines?","A large, experienced, English-speaking workforce that already works US hours.",cr) + \
      answer_box("Why hire a virtual receptionist from the Philippines?","The Philippines combines strong English proficiency, deep familiarity with American business culture and one of the world's largest IT and business-process workforces, much of which already works US hours. That makes it a practical place to hire experienced receptionists and dispatchers for US home service businesses at a lower total cost than a local hire.") + \
      f'<section class="section"><div class="wrap">{why_block()}</div></section>' + \
      stats([("message","#28","Global rank, EF English Proficiency Index 2025"),("users","1.9M","IT &amp; business-process workers (IBPAP, 2025)"),("award","2-5 yrs","Experience per Top Dispatch secretary"),("clock","48-72h","From sign-up to first shift")]) + f'''
<section class="section"><div class="narrow prose">
 <h2>Your Receptionist Works Your Clock</h2>
 <p>Manila runs 12 to 16 hours ahead of the mainland US, depending on daylight saving time. Your secretary works the Philippine night shift so they are fully on during your business day, whether you are in New York, Chicago, Denver or Los Angeles.</p>
 <h3>Experience that transfers</h3>
 <p>Many of our secretaries come from US-facing call centers and BPO roles where they handled scheduling, customer service and outbound calling. We add trade-specific training so they understand furnaces, sewer lines and torsion springs before day one.</p>
 <h3>What time your receptionist starts</h3>
 <p>Manila does not use daylight saving time, so the gap to the US changes twice a year. Here is when an 8:00 AM start in your time zone happens in Manila:</p>
 <div class="table-wrap"><table style="min-width:520px"><thead><tr><th scope="col">Your time zone</th><th scope="col">8:00 AM your time is, in Manila</th><th scope="col">Hours ahead</th></tr></thead><tbody>
 <tr><th scope="row">Eastern (EDT / EST)</th><td>8:00 PM / 9:00 PM</td><td>12 / 13</td></tr>
 <tr><th scope="row">Central (CDT / CST)</th><td>9:00 PM / 10:00 PM</td><td>13 / 14</td></tr>
 <tr><th scope="row">Mountain (MDT / MST)</th><td>10:00 PM / 11:00 PM</td><td>14 / 15</td></tr>
 <tr><th scope="row">Pacific (PDT / PST)</th><td>11:00 PM / midnight</td><td>15 / 16</td></tr></tbody></table></div>
 <h3>Common concerns, answered honestly</h3>
 <p><strong>Accent.</strong> Filipino English is generally easy for American callers to follow, but voices differ. That is why you interview your receptionist before they start.</p>
 <p><strong>Power and internet.</strong> Outages can happen anywhere. Ask any offshore provider, including us, what backup internet and power the receptionist has and what happens to your line if they drop.</p>
 <p><strong>Turnover.</strong> High churn is the main weakness of large offshore call centers. A dedicated placement with one client, steady hours and clear expectations tends to keep people longer. Ask providers how they handle a replacement if someone leaves.</p>
 <p><strong>Data access.</strong> Give your receptionist their own logins with limited permissions, never shared passwords. See <a href="/how-it-works/">how onboarding and access work</a>.</p>
 <h3>Sources</h3>
 <p>English ranking: <a href="https://www.ef.com/wwen/epi/" rel="noopener">EF English Proficiency Index</a>. Workforce figure: IBPAP industry estimates reported for end of 2025.</p>
</div></section>
<section class="section bg-2"><div class="wrap"><div class="head"><h2>Hiring in the Philippines FAQ</h2></div>{faq_block(wf)}</div></section>''' + cta("Meet Your Philippine-Based Secretary","Interview your match before you commit. Live in 48 to 72 hours.")
    page("/why-the-philippines/","Why Hire a Virtual Receptionist from the Philippines | Top Dispatch",
         "English proficiency, US business culture and a 1.9M-strong BPO workforce. Why Top Dispatch staffs home service receptionists from the Philippines.",body,None,[faq_ld(wf)],cr)

# ================= GUIDES =================
GUIDES = [
 dict(slug="answering-service-cost", title="Answering Service Cost in 2026: Per Month, Minute & Call",
  updated="2026-12-23", updated_txt="December 23, 2026",
  h1a="Answering Service Cost", h1b="& Pricing in 2026",
  meta="How much does an answering service cost? 2026 prices per month, minute and call, a cost calculator, worked examples by call volume and hidden fees.",
  lead="What an answering service costs per month, per minute and per call in 2026, a calculator for your own call volume, worked examples, the fees that inflate the bill, and how to compare quotes on cost per booked job.",
  answer="A live answering service usually costs about $99 to $395 a month for 50 to 100 minutes, which works out to roughly $2 to $5 a minute, or $8.50 to $11.50 per call. Busy businesses using 500 minutes pay about $975 to $1,725 a month. AI answering costs about $25 to $300 a month. A dedicated remote receptionist is a flat monthly fee, so the cost does not rise with call volume.",
  faqs=[
   ("How much does an answering service cost per month?","Live answering plans commonly cost about $99 to $395 a month for 50 to 100 minutes, $350 to $720 for 200 minutes and $975 to $1,725 for 500 minutes. Virtual receptionist plans that book and qualify callers start around $130 to $350 and commonly reach $400 to $1,200 or more at 100 to 200 calls. The real number depends on your call volume, call length and hours covered."),
   ("What is the average cost of an answering service?","There is no single average, because prices depend on volume. For a small business using 100 to 200 minutes a month, live answering typically lands between about $350 and $720. Use the calculator in this guide with your own call count and length for a realistic figure."),
   ("How much do answering services charge per minute?","Live answering bundles work out to roughly $1.95 to $5.00 a minute, and overage after the bundle is commonly $1.49 to $5.40 a minute. AI answering is far cheaper per minute, about $0.07 to $0.29, but handles simpler calls."),
   ("How much does an answering service cost per call?","Live per-call pricing commonly runs about $8.50 to $11.50 a call, and AI per-call pricing about $0.70 to $3.00. Short calls, spam and wrong numbers can still count, so ask how a billable call is defined."),
   ("How much does an AI answering service cost?","AI answering plans commonly cost about $25 to $300 a month, with most full-featured plans around $50 to $160. They suit simple questions and message-taking; calls that need judgment, quoting or dispatch still need a person."),
   ("How can I lower my answering service cost?","Cover only the hours you need, screen spam numbers, keep greetings short without cutting intake questions, pick a bundle that fits your real volume so you avoid overage, and compare a flat monthly fee once your volume is steady."),
   ("How much does a 24/7 answering service cost?","Round-the-clock coverage costs more than business-hours-only plans, either through after-hours surcharges on per-minute plans or more paid hours on a flat-fee plan. Price the nights and weekends you actually need rather than defaulting to 24/7."),
   ("Are there setup fees or hidden charges?","Some providers charge setup or onboarding fees, monthly minimums, overage rates, holiday surcharges and extra for appointment booking or CRM integration. Ask for every fee in writing before you sign."),
   ("Is an answering service cheaper than hiring a receptionist?","Usually. The median US receptionist earns $18.27 an hour, about $38,010 a year, before payroll taxes, benefits and cover for sick days (BLS, May 2025). An answering service or remote receptionist typically costs a fraction of that, but compare what each one actually does on the call."),
   ("What is the cheapest type of answering service?","AI answering and low-volume per-call plans have the lowest entry prices, often under $100 a month. They suit simple questions and message-taking. If calls need judgment, quoting or dispatch, a cheap plan that loses jobs can cost more than it saves."),
   ("How much does Top Dispatch cost?","Top Dispatch charges one flat monthly fee for a dedicated receptionist, sized by the hours and tasks you need. There are no per-minute charges, no setup fee and no long-term contract. Leave your details for a quote, usually the same day."),
  ],
  sources=[("OnceHub: Answering service cost in 2026 (prices checked December 2026)","https://www.oncehub.com/blog/answering-service-cost"),
           ("Trillet: How much does an answering service cost (2026)","https://trillet.ai/blogs/how-much-does-an-answering-service-cost"),
           ("CloudTalk: How much does a virtual receptionist cost","https://www.cloudtalk.io/blog/how-much-does-a-virtual-receptionist-cost-in-2025/"),
           ("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm")],
  sections=[
   ("How much does an answering service cost per month?","<p>For most small businesses the monthly bill lands in one of these bands, depending on volume and what the service does on the call (<a href=\"https://www.oncehub.com/blog/answering-service-cost\" rel=\"noopener\" target=\"_blank\">OnceHub, December 2026</a>):</p><div class=\"table-wrap\"><table style=\"min-width:520px\"><thead><tr><th scope=\"col\">Type</th><th scope=\"col\">Entry plans</th><th scope=\"col\">Busier businesses</th></tr></thead><tbody><tr><th scope=\"row\">Live answering (messages, transfers)</th><td>$99 to $395 for 50 to 100 minutes</td><td>$350 to $720 for 200 minutes; $975 to $1,725 for 500 minutes</td></tr><tr><th scope=\"row\">Virtual receptionist (books and qualifies)</th><td>$130 to $350</td><td>$400 to $1,200+ at 100 to 200 calls</td></tr><tr><th scope=\"row\">AI answering</th><td>$25 to $160</td><td>Up to about $300</td></tr></tbody></table></div><p class=\"mt-s\">Inside a bundle, live answering works out to roughly $1.95 to $5.00 a minute. Prices are published list prices checked in December 2026 and change often. Your quote will depend on four things: how many calls you get, how long they last, which hours you need covered and how much work happens on each call.</p>"),
   ("Answering service cost by call volume: worked examples","<p>Per-minute plans are the most common pricing model, so the easiest way to estimate your bill is calls &times; average minutes &times; rate. Home service intake calls are rarely short; the examples below assume 3 minutes a call.</p><div class=\"table-wrap\"><table style=\"min-width:560px\"><caption>Example monthly cost on a per-minute plan (3-minute average call)</caption><thead><tr><th scope=\"col\">Calls a month</th><th scope=\"col\">Minutes</th><th scope=\"col\">At $2/min</th><th scope=\"col\">At $3/min</th><th scope=\"col\">At $4/min</th></tr></thead><tbody><tr><th scope=\"row\">100 (owner-operator)</th><td>300</td><td>$600</td><td>$900</td><td>$1,200</td></tr><tr><th scope=\"row\">300 (2 to 4 trucks)</th><td>900</td><td>$1,800</td><td>$2,700</td><td>$3,600</td></tr><tr><th scope=\"row\">600 (busy season or larger shop)</th><td>1,800</td><td>$3,600</td><td>$5,400</td><td>$7,200</td></tr></tbody></table></div><p class=\"muted\" style=\"font-size:.8rem\">Illustrative arithmetic, not a quote. Bundles, rounding rules and overage rates change the real figure.</p><p>Notice how fast the bill climbs in a peak month. That is the main reason steady-volume shops look at a flat monthly fee instead: the price stays the same in July as in March.</p>"),
   ("Per-call pricing: worked examples","<p>Per-call plans are simpler to read but climb just as fast. At published live rates of about $8.50 to $11.50 a call:</p><div class=\"table-wrap\"><table style=\"min-width:480px\"><caption>Example monthly cost on a per-call plan</caption><thead><tr><th scope=\"col\">Calls a month</th><th scope=\"col\">At $8.50/call</th><th scope=\"col\">At $11.50/call</th></tr></thead><tbody><tr><th scope=\"row\">100</th><td>$850</td><td>$1,150</td></tr><tr><th scope=\"row\">300</th><td>$2,550</td><td>$3,450</td></tr><tr><th scope=\"row\">600</th><td>$5,100</td><td>$6,900</td></tr></tbody></table></div><p class=\"muted\" style=\"font-size:.8rem\">Illustrative arithmetic, not a quote.</p><p>AI plans price calls far lower, about $0.70 to $3.00 each, but they suit routine questions and messages rather than emergency triage or quoting.</p>"),
   ("Answering service cost calculator","<p>Enter your own numbers to estimate a month on a per-minute plan and a per-call plan, and what each booked job costs you. The starting values are mid-range 2026 prices.</p><div class=\"calc\" data-costcalc><div class=\"card\"><div class=\"field\"><label for=\"cc-calls\">Calls a month</label><input id=\"cc-calls\" name=\"calls\" type=\"number\" min=\"0\" value=\"300\" inputmode=\"numeric\"></div><div class=\"field\"><label for=\"cc-min\">Average minutes per call</label><input id=\"cc-min\" name=\"mins\" type=\"number\" min=\"0\" step=\"0.5\" value=\"3\" inputmode=\"decimal\"></div><div class=\"field\"><label for=\"cc-ppm\">Price per minute ($)</label><input id=\"cc-ppm\" name=\"ppm\" type=\"number\" min=\"0\" step=\"0.05\" value=\"2.50\" inputmode=\"decimal\"></div><div class=\"field\"><label for=\"cc-ppc\">Price per call ($)</label><input id=\"cc-ppc\" name=\"ppc\" type=\"number\" min=\"0\" step=\"0.5\" value=\"9.50\" inputmode=\"decimal\"></div><div class=\"field\" style=\"margin:0\"><label for=\"cc-jobs\">Jobs booked from those calls</label><input id=\"cc-jobs\" name=\"jobs\" type=\"number\" min=\"0\" value=\"80\" inputmode=\"numeric\"></div></div><div class=\"card result\" aria-live=\"polite\"><span class=\"muted\" style=\"font-size:.85rem\">Per-minute plan, per month</span><b class=\"grad\" data-ppm-out>$0</b><small class=\"mt-s\">Per-call plan: <strong data-ppc-out>$0</strong> a month</small><small class=\"mt-s\">Cost per booked job: <strong data-cpj-out>$0</strong> (per minute) or <strong data-cpj2-out>$0</strong> (per call)</small><small class=\"mt-s\">Compare with a <a href=\"/contact/\">flat monthly quote</a>, which stays the same in a busy month.</small></div></div><p class=\"muted mt-s\" style=\"font-size:.8rem\">Estimates only. Bundles, rounding rules, minimums and overage change the real bill.</p>"),
   ("Typical 2026 price ranges", MARKET_TABLE + "<p>The in-house figure is only the wage. Employer payroll taxes, benefits, recruiting, training and cover for sick days and holidays sit on top, and one person still only covers one shift. That is why owners compare a flat monthly fee for a dedicated remote receptionist against the fully loaded cost of a local hire, not just the hourly rate.</p>"),
   ("Answering service pricing models explained","<p><strong>Per minute.</strong> The most common model for shared answering services. You buy a bundle of minutes each month and pay overage when you go over. Watch how minutes are counted: some providers round each call up, or count hold and transfer time.</p><p><strong>Per call.</strong> A set price per answered call. Simple to budget at low volume, but expensive in a busy season and it often doesn't include booking or dispatch.</p><p><strong>Flat monthly.</strong> You pay for a person's time, regardless of how many calls come in. This is how Top Dispatch prices a dedicated receptionist.</p>"),
   ("Fees to ask about","<ul><li>Setup or onboarding fees</li><li>Monthly minimums</li><li>Overage rates</li><li>After-hours, weekend or holiday surcharges</li><li>Charges for appointment booking, warm transfers or software integration</li><li>Long-term contract and cancellation terms</li></ul><p>Top Dispatch has no setup fees and no long-term contract. Service is month to month.</p>"),
   ("Peak season: what a heat wave does to the bill","<p>Home service call volume is seasonal. Take an HVAC company that normally gets 300 calls a month at 3 minutes each. On a $2.50-a-minute plan that is about $2,250. In a heat-wave month calls can double; 600 calls at the same length is about $4,500, and any minutes past the bundle are billed at the overage rate, commonly $1.49 to $5.40 a minute.</p><p>Plumbers see the same jump after a hard freeze, and roofers after a hail storm. A flat monthly fee for a dedicated receptionist costs the same in the busiest month as in the quietest, which is why seasonal trades compare the two. See how that works for an <a href=\"/industries/hvac-answering-service/\">HVAC answering service</a>.</p>"),
   ("When per-minute gets expensive","<p>Home service calls are rarely short. A good intake call for a no-heat emergency or a water heater quote takes several minutes, and busy seasons multiply volume. At steady daily volume, the per-minute bill can match or exceed the cost of a dedicated person who also books, dispatches and follows up.</p>"),
   ("How to compare fairly","<p>Estimate your monthly call count and average call length, then price each option against the same month. Add the value of what happens after the call: a message taken versus a job booked and dispatched. Our <a href=\"/pricing/\">missed-call calculator</a> helps put a number on calls that currently go to voicemail.</p>"),
   ("Work out cost per booked job, not cost per minute","<p>The cheapest plan on paper is not always the cheapest service. What matters is how much you pay for each job that actually lands on your calendar.</p><p>Take a shop that receives 300 calls a month, of which 120 are genuine service requests. If a message-taking service passes all 120 on as messages and you call back, some of those callers will already have booked a competitor. If a receptionist books most of them while the caller is still on the line, more of the 120 become jobs.</p><p>So compare options like this: <strong>monthly cost ÷ jobs booked = cost per booked job</strong>. A higher monthly fee that books more jobs can be the lower cost per job. Run the numbers with your own call log and average ticket. The <a href=\"/pricing/\">missed-call calculator</a> helps estimate what is slipping through today.</p>"),
   ("How to lower your answering service cost","<ul><li><strong>Cover the hours you need.</strong> Many owners only need evenings and weekends, or overflow when the office line is busy.</li><li><strong>Block spam and robocalls.</strong> Ask whether spam counts as a billable call or minute, and use your phone system's spam filtering.</li><li><strong>Shorten the greeting, not the intake.</strong> Cutting a long script saves seconds; cutting intake questions costs jobs.</li><li><strong>Right-size the bundle.</strong> Look at three months of call logs and pick a plan that avoids regular overage.</li><li><strong>Book on the first call.</strong> A message that needs a callback costs you twice: the minutes and your own time.</li><li><strong>Switch to a flat fee when volume is steady.</strong> Past a few hundred calls a month, a dedicated receptionist is often the lower cost per booked job.</li></ul>"),
   ("What pushes the price up or down","<ul><li><strong>Hours covered.</strong> Business hours only costs less than evenings, weekends or 24/7.</li><li><strong>Call volume and length.</strong> On per-minute plans, longer intake calls and busy seasons raise the bill.</li><li><strong>What happens on the call.</strong> Message-taking is cheapest. Quoting, booking into your software and dispatching are worth more.</li><li><strong>Outbound work.</strong> Confirmations, estimate follow-ups and reactivation calls add value on top of answering.</li><li><strong>Integrations.</strong> Some providers charge extra to connect your calendar or CRM.</li></ul>"),
   ("Questions to ask before you sign","<ul><li>What exactly counts as a billable minute or call, including spam, transfers and hold time?</li><li>What is the overage rate, and what happens in a peak month?</li><li>Will the same person answer my line every day?</li><li>Can they book into my field-service software, or only take messages?</li><li>Are there setup fees, minimum terms or cancellation fees?</li><li>How are emergencies and after-hours calls handled?</li></ul><p>Top Dispatch answers these simply: a flat monthly fee for a dedicated person, no per-minute meter, no setup fee and month-to-month terms. See <a href=\"/answering-service/\">our answering service</a> or our <a href=\"/call-center-services/\">outsourced call center</a> option.</p>"),
   ("Bottom line","<p>Low volume or overflow only? A shared service may be enough. Steady daily calls and you need booking and dispatch? A dedicated receptionist is usually better value. <a href=\"/contact/\">Get a quote</a> for your hours, or read <a href=\"/guides/best-answering-service-for-small-business/\">how to choose the best answering service for a small business</a>.</p>")]),
 dict(slug="best-answering-service-for-small-business", title="Best Answering Service for Small Business: How to Choose",
  updated="2026-12-21", updated_txt="December 21, 2026",
  h1a="Best Answering Service", h1b="for Small Business",
  meta="How to choose the best answering service for a small business: the five types compared, a scoring checklist, test calls to make, and red flags.",
  lead="There is no single best answering service for every small business. This guide compares the five main types, gives you a scorecard and test calls, and shows which type fits which kind of business.",
  answer="The best answering service for a small business is the one that handles your calls the way you would: it answers live, follows your rules, and turns callers into booked work. Compare providers on who answers (shared agents, AI or a dedicated person), what happens on the call, the pricing model, software access and contract terms, then test them with real calls before you sign.",
  faqs=[
   ("What is the best answering service for a small business?","It depends on your calls. A low-volume office that mainly needs messages can do well with a shared per-minute service. A business with steady daily calls that need quoting, booking or dispatch usually gets better value from a dedicated receptionist on a flat monthly fee. Test any provider with your own hardest calls before choosing."),
   ("How much should a small business pay for an answering service?","Live answering plans commonly cost about $99 to $395 a month for 50 to 100 minutes, and virtual receptionist plans that book and qualify callers commonly run $400 to $1,200 or more at 100 to 200 calls. Compare quotes on cost per booked job, not cost per minute. Our answering service cost guide has worked examples."),
   ("What is the difference between an answering service and a call center?","An answering service mainly handles inbound calls for many small clients, usually taking messages or booking appointments. A call center usually runs larger inbound or outbound programs, such as sales, support or collections, for fewer, bigger clients. A dedicated remote receptionist sits between the two: one person who handles one company's calls end to end."),
   ("Is an AI answering service good enough for a small business?","For simple questions, after-hours overflow and booking into open slots, often yes. For emergencies, upset customers, price conversations and anything that needs judgment, a trained person still does better. Many owners combine the two."),
   ("Should my answering service answer in my company name?","Yes. Callers should hear your business name and never know the call was answered elsewhere. Ask every provider for a sample greeting and listen to how they handle a caller who asks where they are based."),
   ("Can an answering service book jobs into my software?","Some can, many cannot. Message-only services send you a summary and you call back. Better services log in to your scheduling or field-service software and book the job while the caller is on the line. Ask which systems they already use."),
   ("How long does it take to set up an answering service?","Shared services can go live within a day using a standard script. A dedicated receptionist trained on your prices, rules and software usually takes a few days. Top Dispatch goes live in 48 to 72 hours for most clients."),
   ("What contract terms should I look for?","Month-to-month terms, no setup fee, clear overage rules and a written cancellation process. Be careful with long minimum terms, auto-renewal and fees for leaving."),
  ],
  sources=[("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm"),
           ("FCC: TCPA applies to AI technologies that generate human voices","https://www.fcc.gov/document/fcc-confirms-tcpa-applies-ai-technologies-generate-human-voices"),
           ("U.S. Small Business Administration: Manage your business","https://www.sba.gov/business-guide/manage-your-business")],
  sections=[
   ("What makes an answering service the best for your business","<p>Owners who search for the best answering service for a small business usually find lists of brand names. A list cannot tell you which one fits <em>your</em> calls. A dental office that needs messages taken, a law firm that screens new clients and an HVAC company that dispatches emergency calls at midnight need very different things.</p><p>So start with your calls, not the provider. New to the idea? Start with <a href=\"/guides/what-is-an-answering-service/\">what an answering service is and how it works</a>. Then pull a week of call logs and sort the calls into three groups: simple questions (hours, location, price), work requests (a job to book, a quote to schedule), and urgent calls (something that cannot wait). The bigger your second and third groups, the more you need a service that can act on a call rather than just record it.</p>"),
   ("The five types of answering service, compared","<div class=\"table-wrap\"><table style=\"min-width:640px\"><thead><tr><th scope=\"col\">Type</th><th scope=\"col\">Who answers</th><th scope=\"col\">Typical pricing</th><th scope=\"col\">Best for</th><th scope=\"col\">Watch out for</th></tr></thead><tbody>"
     "<tr><th scope=\"row\">Shared message-taking service</th><td>A pool of agents across many clients</td><td>Per minute or per call</td><td>Low volume, simple messages</td><td>Callbacks lose jobs; overage in busy months</td></tr>"
     "<tr><th scope=\"row\">Shared virtual receptionist service</th><td>A pool of trained receptionists</td><td>Per minute, higher tiers for booking</td><td>Appointments, light screening</td><td>Different voice every call; limited software access</td></tr>"
     "<tr><th scope=\"row\">AI answering service</th><td>Voice AI</td><td>Per minute or per call, low entry price</td><td>FAQs, overflow, after hours</td><td>Struggles with judgment calls and upset callers</td></tr>"
     "<tr><th scope=\"row\">Call center</th><td>Agents running a defined program</td><td>Per hour or per agent, often with minimums</td><td>Large inbound or outbound volume</td><td>Minimum terms; built for bigger programs</td></tr>"
     "<tr class=\"us\"><th scope=\"row\">Dedicated remote receptionist</th><td>One person who works only your line</td><td>Flat monthly fee for set hours</td><td>Steady daily calls, booking, dispatch</td><td>Covers set hours; add after-hours cover if needed</td></tr>"
     "</tbody></table></div><p>Price ranges for each type are in our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a>.</p>"),
   ("Answering service vs call center: which does a small business need?","<p>The two terms get mixed up. An answering service is built for many small clients and mostly handles inbound calls: it answers, takes a message or books a slot, and passes the rest to you. A call center is built for larger programs, such as a sales campaign, a support line or collections, often with minimum volumes and longer contracts.</p><p>Most small businesses need an answering service or a receptionist, not a call center. The exception is a company that runs steady outbound work, such as estimate follow-ups or customer reactivation. In that case a dedicated person who does both inbound and outbound often makes more sense than two separate vendors. Our <a href=\"/call-center-services/\">call center services for small business</a> page explains how that works with a dedicated team.</p>"),
   ("A scorecard for comparing providers","<p>Score each provider from 1 to 5 on these eight points. Weight the first three most heavily, because they decide whether a call becomes work.</p><ol>"
     "<li><strong>Who answers.</strong> The same person every day, a small team, a large pool or AI.</li>"
     "<li><strong>What happens on the call.</strong> Message only, booking, qualifying, quoting from your price list, or dispatch.</li>"
     "<li><strong>Software access.</strong> Can they work inside your scheduling, CRM or field-service tool, or only send emails?</li>"
     "<li><strong>Your rules.</strong> Can they follow written emergency rules, service areas and exclusions without calling you?</li>"
     "<li><strong>Pricing model.</strong> Per minute, per call, or flat fee, and what happens in your busiest month.</li>"
     "<li><strong>Hours.</strong> Business hours, evenings, weekends, holidays, 24/7.</li>"
     "<li><strong>Reporting.</strong> Call summaries, recordings and a weekly view of calls answered and jobs booked.</li>"
     "<li><strong>Terms.</strong> Setup fees, minimum terms, cancellation and who owns your call data.</li></ol>"),
   ("Five test calls to make before you sign","<p>Do not judge an answering service on its website. Call it, or ask for a trial, and make these calls yourself or have a friend make them:</p><ol>"
     "<li><strong>The price shopper:</strong> \"How much do you charge to come out?\" Do they give your fee or dodge the question?</li>"
     "<li><strong>The urgent call:</strong> a real emergency from your trade or industry. Do they ask the right follow-up questions and reach the right person?</li>"
     "<li><strong>The out-of-area caller:</strong> a ZIP code you do not serve. Do they handle it politely without booking it?</li>"
     "<li><strong>The upset customer:</strong> someone unhappy with a past job. Do they stay calm and take ownership?</li>"
     "<li><strong>The booking:</strong> a routine job. Does it end up in your calendar with the details your team needs?</li></ol>"
     "<p>Score each call on the scorecard above. The gap between providers is usually obvious within an hour.</p>"),
   ("Questions to ask every provider","<ul><li>Will the same person answer my line every day? Can I speak to them first?</li><li>Have your receptionists handled calls in my industry before?</li><li>Exactly what counts as a billable minute or call, including spam, transfers and hold time?</li><li>What is the overage rate, and is there a cap?</li><li>Can you log in to my software and book jobs, or only send messages?</li><li>How do you handle emergencies and after-hours calls?</li><li>Are there setup fees, minimum terms or cancellation fees?</li><li>Who can access my customer data, and where is it stored?</li></ul>"),
   ("Red flags","<ul><li>No trial, no sample calls and no way to speak to the person who will answer.</li><li>Pricing that only makes sense at your quietest month.</li><li>\"We take detailed messages\" as the answer to every question about booking.</li><li>Scripts that cannot be changed without a fee.</li><li>Long contracts with auto-renewal and cancellation charges.</li><li>Outbound calling with AI voices and no clear answer on consent. The <a href=\"https://www.fcc.gov/document/fcc-confirms-tcpa-applies-ai-technologies-generate-human-voices\" rel=\"noopener\" target=\"_blank\">FCC has confirmed</a> that AI-generated voices count as artificial voices under the TCPA.</li></ul>"),
   ("Which type is best for which business","<ul><li><strong>A handful of calls a day, mostly questions:</strong> a shared message-taking service or an AI answering service is often enough.</li><li><strong>Appointment-based offices:</strong> a shared virtual receptionist service that books into your calendar.</li><li><strong>Home service and trade businesses with steady calls, emergencies and dispatch:</strong> a dedicated remote receptionist, with after-hours cover for nights and weekends. See our <a href=\"/industries/\">answering services by industry</a>, such as the <a href=\"/industries/hvac-answering-service/\">HVAC answering service</a> and <a href=\"/industries/plumbing-answering-service/\">plumbing answering service</a> pages.</li><li><strong>Large inbound or outbound programs:</strong> a call center or a dedicated team.</li></ul>"),
   ("Hiring in-house vs outsourcing","<p>An in-house receptionist gives you full control, but the cost goes beyond the wage. The median US receptionist earned $18.27 an hour, about $38,010 a year, in May 2025 according to the <a href=\"https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm\" rel=\"noopener\" target=\"_blank\">Bureau of Labor Statistics</a>, before payroll taxes, benefits, training and cover for sick days and holidays. One person also covers one shift. That is why many small businesses compare a local hire against an outsourced service on fully loaded cost and hours covered, not just the hourly rate. Our <a href=\"/guides/how-to-hire-a-virtual-receptionist/\">virtual receptionist hiring guide</a> walks through both routes.</p>"),
   ("Where Top Dispatch fits","<p>Top Dispatch is built for one situation: US home service businesses whose calls need action, not messages. You get a dedicated receptionist from the Philippines who answers in your company name, works inside your software, follows your emergency rules and books jobs while the caller is on the line, for a flat monthly fee with no setup fee or long-term contract. If your business mostly needs messages taken, a cheaper shared service may suit you better, and we will say so. <a href=\"/contact/\">Tell us about your calls</a> and we will recommend the right setup.</p>")]),
 dict(slug="what-is-an-answering-service", title="What Is an Answering Service? How It Works and Who Needs One",
  updated="2026-12-21", updated_txt="December 21, 2026",
  h1a="What Is an", h1b="Answering Service?",
  meta="What an answering service is, how it works step by step, the main types, what it costs, and how to tell whether your business needs one.",
  lead="A plain-English explanation of answering services: what they do, how calls reach them, the main types, what they cost, and the signs your business is ready for one.",
  answer="An answering service is a company that answers your business phone calls when you can't. Your calls are forwarded to trained agents, AI or a dedicated receptionist, who greet callers in your company name, take messages, answer common questions, book appointments or pass urgent calls to you, and then send you a summary of every call.",
  faqs=[
   ("What does an answering service do?","It answers calls in your business name when you are busy or closed. Depending on the plan, it takes messages, answers common questions, books appointments, screens new leads, transfers urgent calls and sends you a summary of every call."),
   ("How does an answering service work?","You forward your business number to the service, either all the time or only when you don't pick up. Their agent or system answers with your greeting, follows the script you agreed, and passes the result to you by text, email, an app or your own software."),
   ("Is an answering service the same as a virtual receptionist?","Not quite. Many answering services focus on taking messages. A virtual receptionist usually does more on the call, such as booking appointments, qualifying leads and working in your software. The terms overlap, so ask each provider exactly what happens on a call."),
   ("Will callers know they reached an answering service?","A good service answers in your company name and follows your script, so most callers simply feel they reached your office. A dedicated receptionist who knows your business makes this even more seamless."),
   ("How much does an answering service cost?","Live answering commonly costs about $99 to $395 a month for 50 to 100 minutes, and services that book and qualify callers commonly cost $400 to $1,200 or more at 100 to 200 calls. Pricing is usually per minute, per call or a flat monthly fee."),
   ("Do I keep my phone number?","Yes. You keep your number and forward calls to the service. If you cancel, you simply turn forwarding off."),
   ("Can an answering service handle emergencies?","Yes, if you give it clear rules. You define what counts as an emergency and who to contact, and the service follows those rules day and night."),
   ("Is an AI answering service an answering service?","Yes. AI answering services use voice software instead of people. They are inexpensive and instant, but they handle unusual or emotional calls less well than a trained person."),
  ],
  sources=[("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm"),
           ("HHS: Business associates under HIPAA","https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html")],
  sections=[
   ("An answering service in one sentence","<p>An answering service answers your business calls on your behalf, so callers reach a live voice instead of voicemail. Plumbers use one so a burst-pipe call at 2 a.m. gets a response. Law firms use one so new clients don't hang up and call the next firm. Small offices use one so the phone doesn't interrupt every meeting.</p><p>The idea is old. What has changed is how much an answering service can do on the call. Many now book jobs, qualify leads and work inside your software, not just take a message.</p>"),
   ("How an answering service works, step by step","<ol><li><strong>You forward your calls.</strong> Your phone provider sends calls to the service either all the time, after a set number of rings, when you're busy, or outside business hours. You keep your own number.</li><li><strong>The service answers in your name.</strong> The agent, receptionist or AI uses your greeting: \"Thanks for calling Rivera Plumbing, how can I help?\"</li><li><strong>They follow your script.</strong> You agree in advance what to ask, what to say about prices, which calls are urgent and who to contact.</li><li><strong>They act on the call.</strong> Depending on the plan, they take a message, answer a question, book an appointment, or transfer or page you for an emergency.</li><li><strong>You get a record.</strong> Each call is summarised by text, email, an app or directly in your CRM or scheduling software.</li></ol>"),
   ("What an answering service can do","<ul><li>Answer every call live, in your company name</li><li>Take detailed messages and send them instantly</li><li>Answer common questions: hours, location, services, basic prices</li><li>Book, confirm and reschedule appointments</li><li>Screen and qualify new leads before they reach you</li><li>Transfer or page you for urgent calls, using your rules</li><li>Cover nights, weekends and holidays</li><li>Make follow-up calls, such as confirmations or estimate follow-ups, on some plans</li></ul>"),
   ("Types of answering services","<p>There are five common types: shared message-taking services, shared virtual receptionist services, AI answering services, call centers, and dedicated remote receptionists. They differ in who answers, what happens on the call and how you pay. We compare them side by side in our guide to <a href=\"/guides/best-answering-service-for-small-business/\">the best answering service for a small business</a>. If you need more than messages, read <a href=\"/guides/what-is-a-virtual-receptionist/\">what a virtual receptionist is</a>.</p><p>Some industries also use specialised services. Medical offices use services set up to handle patient information under HIPAA, which generally requires a <a href=\"https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html\" rel=\"noopener\" target=\"_blank\">business associate agreement</a> with the provider. Home service companies use services trained on trade emergencies and dispatch, like our <a href=\"/answering-service/\">24/7 answering service</a> or a trade-specific <a href=\"/industries/hvac-answering-service/\">HVAC answering service</a> or <a href=\"/industries/plumbing-answering-service/\">plumbing answering service</a>.</p>"),
   ("Answering service vs voicemail","<p>Voicemail is free, but many callers won't leave a message, especially for something urgent. They call the next business on the list. An answering service puts a person (or a capable AI) on the line, gets the caller's details and, on better plans, books the work before the caller hangs up. The question is not whether an answering service costs more than voicemail, but how many jobs voicemail is quietly losing.</p>"),
   ("How much an answering service costs","<p>Most US answering services charge in one of three ways: per minute, per call, or a flat monthly fee. Live answering commonly costs about $99 to $395 a month for 50 to 100 minutes, and services that book and qualify callers commonly run $400 to $1,200 or more at 100 to 200 calls. For worked examples by call volume and the fees to watch for, read <a href=\"/guides/answering-service-cost/\">how much an answering service costs</a>.</p><p>Compare that with hiring: the median US receptionist earned $18.27 an hour in May 2025 according to the <a href=\"https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm\" rel=\"noopener\" target=\"_blank\">Bureau of Labor Statistics</a>, before taxes, benefits and cover for time off.</p>"),
   ("Signs your business needs an answering service","<ul><li>You regularly miss calls while you're on a job, in a meeting or driving.</li><li>Callers hang up on voicemail without leaving a message.</li><li>You spend evenings returning calls and playing phone tag.</li><li>Urgent calls come in after hours and you have no reliable way to catch them.</li><li>Your office staff can't keep up with the phone in busy seasons.</li><li>You've lost jobs because a competitor answered first.</li></ul><p>If two or more of these sound familiar, an answering service will likely pay for itself.</p>"),
   ("How to set up an answering service","<ol><li>List the hours you need covered and what should happen on each type of call.</li><li>Write a short script: greeting, questions to ask, prices you allow them to quote, and your emergency rules.</li><li>Choose how you want call summaries delivered, or give the service access to your scheduling software.</li><li>Set up call forwarding with your phone provider. Most carriers support forwarding all calls, forwarding when busy and forwarding after a set number of rings.</li><li>Make a few test calls, then read summaries daily for the first week and adjust the script.</li></ol><p>Our <a href=\"/how-it-works/\">onboarding process</a> follows these steps and goes live in 48 to 72 hours for most clients.</p>"),
   ("Answering services for home service businesses","<p>Trade businesses have a particular problem: the owner and techs are on jobs, under sinks and on roofs, when the phone rings. Their calls also need action, not just messages: a no-heat call needs triage, a burst pipe needs the shutoff explained, a lockout needs the nearest tech. That is why many home service companies move beyond a message-taking service to a dedicated receptionist who books and dispatches. See how this works for <a href=\"/industries/hvac-answering-service/\">HVAC</a>, <a href=\"/industries/plumbing-answering-service/\">plumbing</a> and <a href=\"/industries/\">other trades</a>.</p>")]),
 dict(slug="what-is-a-virtual-receptionist", title="What Is a Virtual Receptionist? Duties, Cost & How It Works",
  updated="2026-12-22", updated_txt="December 22, 2026",
  h1a="What Is a", h1b="Virtual Receptionist?",
  meta="What a virtual receptionist is, what a virtual receptionist does all day, how it differs from an answering service, what it costs and who needs one.",
  lead="A plain-English guide to virtual receptionists: what they do, how they work with your phone and software, how they compare with answering services, AI and in-house staff, and what they cost.",
  answer="A virtual receptionist is a trained receptionist who works remotely and handles your business calls as if they sat at your front desk. They answer in your company name, answer questions, book appointments into your calendar or software, screen new leads, transfer urgent calls and follow up with customers, usually for a monthly fee instead of a salary.",
  faqs=[
   ("What does a virtual receptionist do?","A virtual receptionist answers your calls in your company name, answers common questions, books and reschedules appointments, qualifies new leads, transfers or flags urgent calls, takes detailed messages and often handles follow-up calls, emails and data entry between calls."),
   ("Is a virtual receptionist a real person?","Usually, yes. The term traditionally means a live, trained person who works remotely. Some companies now sell AI voice tools as virtual receptionists, so ask every provider whether a person or software will answer your calls."),
   ("What is the difference between a virtual receptionist and an answering service?","An answering service mainly answers and takes messages, often with a pool of agents. A virtual receptionist does more on the call: books appointments, works in your software and follows your rules. With a dedicated virtual receptionist, the same person answers every time."),
   ("How much does a virtual receptionist cost?","Shared virtual receptionist services commonly start around $130 to $350 a month and run $400 to $1,200 or more at 100 to 200 calls. A dedicated virtual receptionist is usually a flat monthly fee for set hours. Both are typically far less than the fully loaded cost of an in-house hire."),
   ("Can a virtual receptionist use my scheduling software?","A good one can. You create a user login with only the access they need, and they book, reschedule and add notes directly, so jobs don't wait for you to re-enter messages."),
   ("Where do virtual receptionists work from?","Anywhere with a quiet workspace and a reliable connection. Many US businesses use virtual receptionists based in the US or in the Philippines, which is popular for clear English and overlap with US working hours."),
   ("Is a virtual receptionist good for a small business?","Often, yes. Small businesses miss the most calls because the owner is busy doing the work. A virtual receptionist covers the phone without the cost of a full-time hire, and plans can grow with call volume."),
   ("How quickly can a virtual receptionist start?","Shared services can start within a day or two with a standard script. A dedicated receptionist trained on your business usually takes a few days. Top Dispatch goes live in 48 to 72 hours for most clients."),
  ],
  sources=[("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm"),
           ("U.S. Small Business Administration: Manage your business","https://www.sba.gov/business-guide/manage-your-business")],
  sections=[
   ("Virtual receptionist, defined","<p>A virtual receptionist is a receptionist who isn't in your building. Calls to your business number are routed to them, they answer with your greeting, and they handle the call the way a front-desk person would: answer the question, book the appointment, take the details, or get the caller to the right person.</p><p>The word \"virtual\" only describes where they sit. The work is the same front-desk work small businesses have always needed, without paying for a desk, a full-time salary and cover for days off.</p>"),
   ("What a virtual receptionist does all day","<p>The job splits into three parts.</p><p><strong>Live calls.</strong> New customers, existing customers, suppliers and the occasional wrong number. Each caller is greeted in your company name and handled by your rules.</p><p><strong>Work that follows each call.</strong> Booking the appointment, adding notes to the customer record, sending a confirmation, or passing an urgent issue to you or your on-call staff.</p><p><strong>Work between calls.</strong> Confirming tomorrow's appointments, calling back missed calls, following up on open quotes, answering the shared inbox and keeping your CRM tidy. This is where a dedicated virtual receptionist often adds more value than a pure answering service.</p>"),
   ("How a virtual receptionist works with your phone and software","<ol><li><strong>Calls are forwarded</strong> from your existing number, either all the time, after a few rings, or outside office hours. You keep your number.</li><li><strong>They answer with your script</strong>: greeting, questions to ask, prices they may quote, and what counts as urgent.</li><li><strong>They work in your tools</strong> through their own login, with only the permissions they need, such as your calendar, booking system, CRM or field-service software.</li><li><strong>You get a record</strong> of every call, by email, text, app or directly in your system.</li></ol><p>Good providers also agree how calls are handled when the receptionist is busy, on a break or off sick, so no call goes to voicemail by accident.</p>"),
   ("Virtual receptionist vs answering service vs AI vs in-house","<div class=\"table-wrap\"><table style=\"min-width:640px\"><thead><tr><th scope=\"col\"></th><th scope=\"col\">Answering service</th><th scope=\"col\">AI receptionist</th><th scope=\"col\" class=\"us\">Virtual receptionist</th><th scope=\"col\">In-house receptionist</th></tr></thead><tbody>"
     "<tr><th scope=\"row\">Who answers</th><td>Pool of agents</td><td>Software</td><td class=\"us\">A trained person, often the same one daily</td><td>Your employee</td></tr>"
     "<tr><th scope=\"row\">Main job on the call</th><td>Take messages</td><td>FAQs, simple booking</td><td class=\"us\">Book, qualify, follow your rules</td><td>Everything</td></tr>"
     "<tr><th scope=\"row\">Works in your software</th><td>Rarely</td><td>Through integrations</td><td class=\"us\">Yes, with its own login</td><td>Yes</td></tr>"
     "<tr><th scope=\"row\">Typical cost model</th><td>Per minute or call</td><td>Per minute or call</td><td class=\"us\">Monthly plan or flat fee</td><td>Salary plus taxes and benefits</td></tr>"
     "<tr><th scope=\"row\">Covers sick days and holidays</th><td>Yes</td><td>Yes</td><td class=\"us\">Depends on provider</td><td>No, you arrange cover</td></tr></tbody></table></div>"
     "<p>For a deeper look at the first column, read <a href=\"/guides/what-is-an-answering-service/\">what an answering service is</a>. For the AI question, see <a href=\"/guides/ai-receptionist-vs-human-receptionist/\">AI receptionist vs human receptionist</a>.</p>"),
   ("Shared vs dedicated virtual receptionists","<p>There are two ways to buy a virtual receptionist. A <strong>shared</strong> service gives you access to a team of receptionists who answer for many businesses, usually billed by the minute. A <strong>dedicated</strong> virtual receptionist is one person assigned to your business for set hours, usually billed as a flat monthly fee.</p><p>Shared services suit low or unpredictable call volume. A dedicated receptionist suits businesses with steady daily calls, because the same person learns your customers, prices and quirks and can handle follow-up work in quiet periods.</p>"),
   ("How much a virtual receptionist costs","<p>Shared virtual receptionist services commonly start around $130 to $350 a month and run $400 to $1,200 or more at 100 to 200 calls, depending on included minutes and features (<a href=\"https://www.oncehub.com/blog/answering-service-cost\" rel=\"noopener\" target=\"_blank\">OnceHub, December 2026</a>). A dedicated virtual receptionist is usually priced as a flat monthly fee for the hours you need. Our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a> has worked examples by call volume and the fees to watch for.</p><p>For comparison, the median US receptionist earned $18.27 an hour in May 2025, according to the <a href=\"https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm\" rel=\"noopener\" target=\"_blank\">Bureau of Labor Statistics</a>, before payroll taxes, benefits, training and cover for time off. See our <a href=\"/pricing/\">virtual receptionist pricing</a> for how Top Dispatch charges.</p>"),
   ("Who benefits most from a virtual receptionist","<ul><li><strong>Owner-operators</strong> who are on the job, with customers or driving when the phone rings.</li><li><strong>Small offices</strong> where one person juggles the phone with everything else.</li><li><strong>Businesses with after-hours demand</strong>, such as trades, property managers and clinics.</li><li><strong>Growing companies</strong> that need more phone coverage but aren't ready for another full-time hire.</li><li><strong>Seasonal businesses</strong> whose call volume jumps at certain times of the year.</li></ul>"),
   ("Questions to ask before hiring one","<ul><li>Will a person or AI answer my calls? Will it be the same person each day?</li><li>Can I interview or listen to the receptionist first?</li><li>Can they log in to my calendar, CRM or field-service software?</li><li>How are urgent calls and after-hours calls handled?</li><li>How is pricing calculated, and what happens in a busy month?</li><li>What happens when the receptionist is sick or on leave?</li><li>Who can see my customer data, and how is access removed if we stop?</li></ul><p>Our step-by-step guide on <a href=\"/guides/how-to-hire-a-virtual-receptionist/\">how to hire a virtual receptionist</a> walks through setup and the first 30 days.</p>"),
   ("Virtual receptionists for home service businesses","<p>Trades have a particular version of this problem: the owner and techs are on roofs, under sinks and in crawl spaces when the phone rings, and the calls need action. A no-heat call needs triage, a burst pipe needs the shutoff explained, and a lockout needs the nearest tech. Top Dispatch places <a href=\"/services/virtual-receptionist/\">dedicated virtual receptionists for small businesses</a> in home services, trained on your trade, working in your software and answering in your company name. See how it works for <a href=\"/industries/hvac-answering-service/\">HVAC</a>, <a href=\"/industries/plumbing-answering-service/\">plumbing</a> and <a href=\"/industries/\">other trades</a>.</p>")]),
 dict(slug="ai-receptionist-vs-human-receptionist", title="AI Receptionist vs Human Receptionist: Cost, Calls & Fit",
  updated="2026-12-23", updated_txt="December 23, 2026",
  h1a="AI Receptionist", h1b="vs. Human Receptionist",
  meta="AI vs human receptionist for home service businesses: real calls compared, 2026 costs, hidden costs of AI, hybrid setups and a 30-day test plan.",
  lead="AI voice agents are getting better fast. Here's where they work for home service companies, where a trained human still wins, and how to combine both.",
  answer="An AI receptionist is good at answering instantly, handling simple FAQs and booking open slots, especially after hours. A human receptionist is better at judgment calls: triaging emergencies, calming upset customers, ringing a technician and reshuffling the schedule when jobs collide. Many home service businesses use a human for business hours and dispatch, with AI covering overflow.",
  sections=[
   ("What an AI receptionist actually is","<p>An AI receptionist is a voice agent that answers your business line, talks to the caller in natural language and follows instructions you write in plain English: your hours, service area, prices you allow it to quote and when to transfer. Most connect to a calendar or field-service tool so they can book into open slots, and send you a transcript or summary after each call.</p><p>A human receptionist, whether in-house or a <a href=\"/services/virtual-receptionist/\">dedicated remote receptionist</a>, does the same core job but brings judgment: they notice when a caller's answer changes what should happen next, and they can work inside your systems between calls. That difference is the whole AI vs human receptionist question in one sentence.</p>"),
   ("Where AI receptionists do well","<ul><li>Answering every call instantly, even at 3 AM</li><li>Common questions: hours, service area, basic pricing</li><li>Booking into open calendar slots through integrations</li><li>Handling overflow when lines are busy</li></ul>"),
   ("Where a human receptionist wins","<ul><li>Emergency triage with follow-up questions that depend on the answer</li><li>Talking a caller to the water shutoff or out of a gas smell</li><li>Calling a technician and solving a schedule clash</li><li>Handling complaints, upset customers and sensitive situations</li><li>Following up on estimates and selling maintenance plans</li></ul>"),
   ("Cost comparison: AI vs human receptionist in 2026","<p>On price alone, AI wins easily. Published 2026 list prices put AI answering at about $25 to $300 a month, or roughly $0.07 to $0.29 a minute and $0.70 to $3.00 a call (<a href=\"https://www.oncehub.com/blog/answering-service-cost\" rel=\"noopener\" target=\"_blank\">OnceHub, December 2026</a>). The same source lists live answering at about $99 to $395 a month for 50 to 100 minutes, and virtual receptionist plans that book and qualify callers from about $130 to $350. An in-house receptionist costs far more: the US median wage is $18.27 an hour, about $38,010 a year, before payroll taxes, benefits and cover for sick days (<a href=\"https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm\" rel=\"noopener\" target=\"_blank\">BLS, May 2025</a>).</p><div class=\"table-wrap\"><table style=\"min-width:520px\"><thead><tr><th scope=\"col\">Option</th><th scope=\"col\">How it is priced</th><th scope=\"col\">What you get for it</th></tr></thead><tbody><tr><th scope=\"row\">AI receptionist</th><td>Monthly plan, per minute or per call</td><td>Instant answer, FAQs, simple bookings, summaries</td></tr><tr><th scope=\"row\">Shared live answering service</th><td>Minute bundles or per call, plus overage</td><td>A person answers, takes messages, transfers</td></tr><tr><th scope=\"row\">Dedicated remote receptionist</th><td>Flat monthly fee for set hours</td><td>One trained person who books, triages, dispatches and follows up</td></tr><tr><th scope=\"row\">In-house receptionist</th><td>Wage plus employer costs</td><td>Full control, but one person, one shift, sick days and turnover</td></tr></tbody></table></div><p class=\"mt-s\">The fair comparison is cost per booked job, not cost per call. A $1 AI call that loses a $400 repair is the expensive option. Our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a> has a calculator for this.</p>"),
   ("The hidden costs of an AI receptionist","<p>The monthly plan is rarely the whole bill. Before you switch, count these:</p><ul><li><strong>Setup and upkeep.</strong> Someone has to write and update the instructions every time your prices, hours, service area or on-call rota change. If nobody owns it, the AI keeps quoting last season's fee.</li><li><strong>Callers who hang up on a bot.</strong> Some callers, often the older homeowners who buy big jobs, will not talk to an automated voice. You will not see them in the AI's reports because they never stayed on the line. Compare your missed-call and callback numbers before and after.</li><li><strong>Wrong bookings.</strong> A job booked into the wrong slot, for the wrong trade or outside your area costs a truck roll and a reschedule.</li><li><strong>Escalations that still land on you.</strong> Every call the AI transfers or turns into a message is a call you or your office still handle.</li><li><strong>Busy-month pricing.</strong> Per-minute and per-call plans grow with a heat wave or a storm, exactly when margins are under pressure.</li></ul>"),
   ("Five real calls, AI vs human","<div class=\"table-wrap\"><table style=\"min-width:560px\"><thead><tr><th scope=\"col\">Call</th><th scope=\"col\">AI receptionist</th><th scope=\"col\">Trained human</th></tr></thead><tbody><tr><th scope=\"row\">\"What's your diagnostic fee and do you cover my ZIP?\"</th><td>Handles well if the answers are loaded</td><td>Handles well</td></tr><tr><th scope=\"row\">No heat, elderly parent in the house, 50°F inside</th><td>Can flag urgent; struggles with follow-up judgment</td><td>Asks the right questions, pages on-call, reassures caller</td></tr><tr><th scope=\"row\">Angry customer disputing an invoice</th><td>Often escalates or loops</td><td>De-escalates, checks the job record, resolves or escalates with context</td></tr><tr><th scope=\"row\">Tech running two hours late, three customers affected</th><td>Cannot rearrange the board</td><td>Reshuffles jobs and calls each customer</td></tr><tr><th scope=\"row\">Spam or sales call</th><td>Screens well</td><td>Screens well</td></tr></tbody></table></div><p>The pattern is clear: AI is strong on predictable, repetitive calls. Humans are strong wherever the right answer depends on context, emotion or your schedule.</p>"),
   ("Questions to test any AI receptionist","<ul><li>Call it yourself with your three hardest real calls. Does it book correctly?</li><li>What happens when a caller goes off-script or is upset?</li><li>Can it write into your field-service software, or only send you a summary?</li><li>How is it priced when you have a busy month?</li><li>Can a human take over mid-call?</li></ul>"),
   ("A compliance note on outbound AI calls","<p>In 2024 the FCC confirmed that calls made with AI-generated voices count as artificial or prerecorded voice calls under the Telephone Consumer Protection Act. In practice, using an AI voice for outbound marketing calls needs the same consent as a robocall. Inbound answering is a different situation, but check your own use case with an advisor. A human caller working your own customer lists avoids that question for <a href=\"/services/cold-calling/\">outbound follow-up</a>.</p>"),
   ("How to decide","<ul><li><strong>Under about 10 calls a day, mostly simple questions:</strong> AI or a shared answering service can be enough.</li><li><strong>Steady daily calls, emergencies and dispatch:</strong> a dedicated human usually books more jobs per dollar.</li><li><strong>Both:</strong> a human for the business day and dispatch, with AI or an after-hours human for overflow.</li></ul>"),
   ("A practical combination","<p>Use a dedicated human for your business day and dispatch, and an AI or after-hours human for overflow and nights. Top Dispatch offers an <a href=\"/services/after-hours-answering/\">after hours answering service</a> with a real person if you want humans around the clock.</p>"),
   ("Three hybrid setups that work","<div class=\"table-wrap\"><table style=\"min-width:520px\"><thead><tr><th scope=\"col\">Setup</th><th scope=\"col\">Who answers</th><th scope=\"col\">Best for</th></tr></thead><tbody><tr><th scope=\"row\">Human by day, AI at night</th><td>Dedicated receptionist during business hours; AI takes details and books next-day slots overnight, with a hard rule to page on-call for emergencies</td><td>Owners with few true night emergencies</td></tr><tr><th scope=\"row\">AI first, human on transfer</th><td>AI answers FAQs and screens spam; anything about a repair, a complaint or a price question goes to a person</td><td>High call volume with many simple questions</td></tr><tr><th scope=\"row\">Human around the clock</th><td>Trained people on every shift, using your triage and escalation rules</td><td>Emergency trades: plumbing, HVAC, restoration, locksmith</td></tr></tbody></table></div><p class=\"mt-s\">Whichever you choose, write one set of rules for emergencies, prices and service area, and make both the AI and the people follow it. Mixed answers are what make customers lose trust. See how our <a href=\"/answering-service/\">24/7 and emergency answering service</a> handles the night shift.</p>"),
   ("A 30-day test: AI vs human on your own calls","<p>The only comparison that matters is on your calls, in your season. A simple way to run it:</p><ol><li><strong>Week 0:</strong> pull your last 30 days of call logs and note missed calls, booked jobs and average job value.</li><li><strong>Week 1:</strong> make five test calls to each option using your hardest real situations: an emergency, an upset customer, a price shopper, an out-of-area caller and a reschedule.</li><li><strong>Weeks 2 to 4:</strong> run the option you prefer on live calls, ideally one type of call or one time block at a time, not your whole phone line on day one.</li><li><strong>Day 30:</strong> compare booked jobs, callbacks you still had to make, complaints and the real monthly bill, including overages.</li></ol><p>If the AI books the same jobs with fewer headaches, keep it. If your office is still cleaning up after it, a <a href=\"/guides/how-to-hire-a-virtual-receptionist/\">dedicated virtual receptionist</a> is likely the better buy.</p>")],
  faqs=[
   ("Is an AI receptionist better than a human receptionist?","Neither is better at everything. AI is better at instant answers, simple questions and screening spam at low cost. A human is better at emergencies, upset customers, price conversations and anything that needs your schedule changed. Most home service businesses get the best results by combining both."),
   ("Should I hire a receptionist or use AI?","Use AI if most of your calls are simple and predictable and you have few emergencies. Hire a receptionist, in-house or remote, if your calls involve triage, dispatch, estimates or follow-up, because a booked job is worth far more than the difference in monthly cost."),
   ("How much does an AI receptionist cost?","Published 2026 list prices put AI answering at about $25 to $300 a month, or roughly $0.07 to $0.29 a minute and $0.70 to $3.00 a call (OnceHub, December 2026). Setup time, instruction upkeep and overage in busy months add to that."),
   ("How much does a human receptionist cost?","The US median receptionist wage is $18.27 an hour, about $38,010 a year, before employer costs (BLS, May 2025). A dedicated remote receptionist costs a flat monthly fee for the hours you choose, which is usually well below a local hire."),
   ("Can an AI receptionist handle emergency calls?","It can flag a call as urgent and transfer it, but it struggles with the follow-up questions that decide what to do next, such as whether water can be shut off or whether a no-heat call involves vulnerable people. Many owners keep emergencies with a trained person."),
   ("Do customers mind talking to an AI receptionist?","Some do not mind for simple questions. Others hang up as soon as they hear an automated voice, and those lost callers rarely show up in the AI's own reports. Compare missed calls and booked jobs before and after you switch."),
   ("Can I use AI for outbound calls to customers?","Be careful. The FCC has ruled that AI-generated voices count as artificial voices under the TCPA, so outbound AI calls generally need the same consent as robocalls. Check your use case with an advisor."),
   ("Can AI and a human receptionist work together?","Yes. Common setups are a human by day with AI overnight, or AI answering first and transferring anything about a repair or complaint to a person. Give both the same rules for prices, emergencies and service area.")],
  sources=[("OnceHub: Answering service cost in 2026 (prices checked December 2026)","https://www.oncehub.com/blog/answering-service-cost"),
           ("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm"),
           ("FCC: Declaratory ruling on AI-generated voices in robocalls (Feb 2024)","https://docs.fcc.gov/public/attachments/FCC-24-17A1.pdf"),
           ("FCC: Stop unwanted robocalls and texts","https://www.fcc.gov/consumers/guides/stop-unwanted-robocalls-and-texts")]),
 dict(slug="how-to-hire-a-virtual-receptionist", title="How to Hire a Virtual Receptionist: Steps, Questions & Cost",
  updated="2026-12-23", updated_txt="December 23, 2026",
  h1a="How to Hire a", h1b="Virtual Receptionist",
  meta="How to hire a virtual receptionist for a home service business: where to hire, interview questions, a role-play test, job description and onboarding.",
  lead="A practical checklist for owners: what to prepare, what to ask providers, and how to get your new receptionist productive in the first week.",
  answer="To hire a virtual receptionist, first define the hours and tasks you need covered, then compare providers on whether you get a dedicated person, trade experience, software access, pricing model and contract terms. Interview the candidate, prepare your call script, price sheet and emergency rules, set up logins and call forwarding, and review call summaries daily during the first week.",
  sections=[
   ("1. Define what you need","<p>List the hours that need cover and the tasks: answering, booking, dispatch, estimate follow-up, admin. Most owners start with the phones and add tasks once the receptionist knows the business.</p>"),
   ("Where to hire: three routes compared","<p>There are three common ways to hire a virtual receptionist, and they suit different owners.</p><div class=\"table-wrap\"><table style=\"min-width:560px\"><thead><tr><th scope=\"col\">Route</th><th scope=\"col\">What you get</th><th scope=\"col\">Watch out for</th></tr></thead><tbody><tr><th scope=\"row\">Shared answering service</th><td>A pool of agents answering many businesses, usually billed per minute or per call</td><td>Different voice every call, scripts limited to messages and transfers, overage in busy months</td></tr><tr><th scope=\"row\">Freelancer from a marketplace</th><td>One person you find, vet, pay and manage yourself</td><td>No cover for sick days or quitting, you handle training, contracts and data access alone</td></tr><tr><th scope=\"row\">Managed dedicated receptionist</th><td>One person assigned to your business, recruited and backed up by a provider, flat monthly fee</td><td>Check that you can interview them, that they work in your software and that terms are month to month</td></tr></tbody></table></div><p class=\"mt-s\">If you mostly need messages taken, a shared service is fine. If you need jobs booked and techs dispatched, a dedicated person is the better hire. Not sure which you need? Start with <a href=\"/guides/what-is-a-virtual-receptionist/\">what a virtual receptionist does</a>.</p>"),
   ("Skills to look for in a home service receptionist","<ul><li><strong>Clear, calm phone English</strong> that your customers understand on the first try.</li><li><strong>Typing while talking:</strong> booking a job in your software while the caller is still on the line.</li><li><strong>Trade sense:</strong> knowing that \"water coming through the ceiling\" outranks \"noisy furnace\".</li><li><strong>Following rules exactly:</strong> quoting your diagnostic fee as written, every time.</li><li><strong>Judgment when rules run out:</strong> knowing when to page you instead of guessing.</li><li><strong>Written updates:</strong> short, accurate notes your techs can read in the truck.</li></ul>"),
   ("2. Questions to ask providers","<ul><li>Will I have the same person every day?</li><li>Have they worked in my trade?</li><li>Can I interview them first?</li><li>Will they work inside my software?</li><li>How is pricing calculated, and is there a contract?</li><li>What happens when they're sick?</li></ul>"),
   ("Interview questions and a five-minute role-play","<p>Always interview the person who will answer your phone, not a salesperson. Ask these, then run a role-play where you play the customer.</p><ul><li>Tell me about a call where the customer was angry. What did you say?</li><li>What would you do if a caller asks for a price you have not been given?</li><li>Which field-service or CRM tools have you used, and what did you do in them?</li><li>How do you write a job note for a technician?</li><li>If the on-call tech does not answer a page, what is your next step?</li></ul><p><strong>Role-play 1:</strong> \"My AC stopped and my mother is in the house, it is 95 degrees.\" Listen for: address and service area check, urgency questions, your fee quoted, a clear next step.</p><p><strong>Role-play 2:</strong> \"Your tech never showed up yesterday.\" Listen for: an apology without blame, checking the job record, a firm new time, and a note to you.</p><p><strong>Role-play 3:</strong> \"How much to replace a water heater?\" Listen for: not inventing a price, booking an estimate instead.</p>"),
   ("3. Prepare your playbook","<p>Write down your greeting, services and exclusions, price sheet, service area, technician skills, on-call rota and emergency rules. This is what turns a good receptionist into <em>your</em> receptionist.</p>"),
   ("4. Set up access","<p>Create a user login in your field-service software and phone system with only the permissions needed. Forward your line or add the receptionist to your ring group.</p>"),
   ("A job description you can copy","<p><strong>Virtual receptionist, [Company name], [trade], [hours and US time zone]</strong></p><p>We are a [trade] company serving [area]. You will answer our phone line in our company name, book service calls and estimates into [software], follow our emergency rules after hours and keep customers updated when schedules change.</p><ul><li>Answer inbound calls live and return missed calls within [X] minutes</li><li>Book jobs with full notes: address, problem, access, equipment details</li><li>Quote only the prices on our price sheet and offer the next available slot</li><li>Page the on-call technician for emergencies on our list</li><li>Confirm tomorrow's appointments and follow up on open estimates</li><li>Send a daily summary of calls, bookings and open issues</li></ul><p><strong>Must have:</strong> excellent spoken English, a quiet workspace, reliable internet with backup, and experience with any scheduling or CRM tool. Home service experience is a strong plus.</p>"),
   ("Data access and security checklist","<p>A virtual receptionist will see customer names, addresses and phone numbers. Treat their access the way you would an employee's:</p><ul><li>Give them their own login, never a shared owner password</li><li>Use the lowest permission level that lets them book and update jobs; no access to payouts or full card numbers</li><li>Turn on two-factor authentication where your software supports it</li><li>Keep a written list of every system they can access</li><li>Remove access the same day the engagement ends</li></ul><p>The <a href=\"https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business\" rel=\"noopener\" target=\"_blank\">FTC's guide to protecting personal information</a> is a good plain-English checklist for small businesses.</p>"),
   ("Hiring a virtual receptionist from the Philippines","<p>The Philippines is one of the largest sources of English-speaking remote support staff, with a mature call center industry (<a href=\"https://www.ibpap.org/\" rel=\"noopener\" target=\"_blank\">IBPAP</a>) and consistently high English proficiency rankings in Asia (<a href=\"https://www.ef.com/wwen/epi/\" rel=\"noopener\" target=\"_blank\">EF EPI</a>). Three practical points for US owners:</p><ul><li><strong>Time zones:</strong> Manila is UTC+8 and does not use daylight saving time, so it is 13 hours ahead of US Eastern in winter and 12 in summer. Receptionists who cover US business hours work a night shift, which is normal in the industry.</li><li><strong>Accent and phone manner:</strong> judge it yourself in the interview and role-play, not from a profile.</li><li><strong>Backup:</strong> ask what happens during a power or internet outage and who covers sick days.</li></ul><p>More detail is on our <a href=\"/why-the-philippines/\">why the Philippines</a> page.</p>"),
   ("Compare the real cost of each option", MARKET_TABLE + "<p>Remember to compare fully loaded costs. A local hire's wage is only the start, and one person covers one shift. A dedicated remote receptionist on a flat monthly fee often covers more hours for less, but only if they can book and dispatch, not just take messages.</p>"),
   ("Red flags when choosing a provider","<ul><li>You can't speak to the person who will answer your phone</li><li>Pricing is per minute with a high overage rate and no cap</li><li>They can't log in to your scheduling or field-service software</li><li>Long minimum terms or cancellation fees</li><li>No clear plan for sick days, holidays or turnover</li><li>Vague answers about who can access your customer data</li></ul>"),
   ("5. Run the first week closely","<p>Read call summaries daily, correct anything early and add notes to the playbook. A simple week-one plan:</p><ul><li><strong>Day 1:</strong> walk through the playbook together and make 5 test calls, including one emergency.</li><li><strong>Day 2:</strong> live calls during your busiest hours with you or your office manager listening or reviewing every booking.</li><li><strong>Days 3 to 4:</strong> add confirmations and estimate follow-ups in quiet hours.</li><li><strong>Day 5:</strong> review every call summary, fix gaps in the price sheet or emergency rules, and decide on after-hours or overflow cover.</li></ul><p>By week two most owners are spending far less time on the phone. <a href=\"/how-it-works/\">See how Top Dispatch onboarding works</a>.</p>"),
   ("6. Score it after 30 days","<p>Judge the hire on results, not impressions. After a month, look at: share of calls answered live, jobs booked from inbound calls, callbacks from customers asking where the tech is, open estimates followed up, and how much of your own day you got back. If the numbers are not moving, the script or the fit needs work, and a good provider will help fix either.</p>")],
  faqs=[
   ("How do I hire a virtual receptionist?","Decide the hours and tasks you need, choose a route (shared service, freelancer or managed dedicated receptionist), interview the person who will answer, run a short role-play, then give them a playbook, their own logins and call forwarding. Review every call summary in the first week."),
   ("Where can I hire a virtual receptionist?","From a shared answering service, from a freelance marketplace, or from a provider that assigns a dedicated receptionist. Home service businesses that need booking and dispatch usually do best with a dedicated person backed by a provider."),
   ("What should I ask in a virtual receptionist interview?","Ask about handling angry callers, what they do when they do not know a price, which scheduling tools they have used and how they write job notes. Then role-play an emergency, a complaint and a price question."),
   ("How much does it cost to hire a virtual receptionist?","Shared plans that book and qualify callers start around $130 to $350 a month, and busier plans run $400 to $1,200 or more (OnceHub, December 2026). A dedicated receptionist is usually a flat monthly fee for set hours. Our answering service cost guide has the full ranges."),
   ("Can a virtual receptionist use my field-service software?","Yes, if you give them their own user login. Most home service owners give booking and job-update permissions only, with no access to payouts or full payment details."),
   ("How long does it take to set up a virtual receptionist?","With a written playbook, logins and call forwarding ready, many businesses are live in 48 to 72 hours. Expect the first week to involve daily corrections."),
   ("Is it safe to give a virtual receptionist access to customer data?","It can be, with the same controls you use for staff: individual logins, the lowest permission level that works, two-factor authentication and removing access the day the engagement ends."),
   ("Should my virtual receptionist work in my time zone?","They should work your hours. Receptionists in the Philippines covering US business hours work a night shift locally, which is standard in the call center industry.")],
  sources=[("OnceHub: Answering service cost in 2026 (prices checked December 2026)","https://www.oncehub.com/blog/answering-service-cost"),
           ("U.S. Bureau of Labor Statistics: Receptionists (pay and outlook)","https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm"),
           ("FTC: Protecting personal information, a guide for business","https://www.ftc.gov/business-guidance/resources/protecting-personal-information-guide-business"),
           ("EF English Proficiency Index","https://www.ef.com/wwen/epi/"),
           ("IT & Business Process Association of the Philippines (IBPAP)","https://www.ibpap.org/")]),
]
def guides_hub():
    cr=[("Home","/"),("Guides","/guides/")]
    cards="".join(f'<a class="card t-cyan" href="/guides/{g["slug"]}/"><div class="ic">{I("book")}</div><h3>{g["h1a"]} {g["h1b"]}</h3><p>{g["lead"]}</p><span class="more">Read the guide {I("arrow")}</span></a>' for g in GUIDES)
    body = hero_sub("book","Owner Resources","Guides for","Home Service Owners","Plain-English guides on answering services, receptionists and running a tighter front office.",cr) + \
      f'<section class="section-tight" style="padding-bottom:96px"><div class="wrap grid g3">{cards}</div></section>' + cta("Prefer to Talk It Through?","Tell us about your business and we'll recommend the right coverage.")
    page("/guides/","Guides for Home Service Owners | Top Dispatch",
         "Guides for home service owners on answering service costs, AI vs. human receptionists and how to hire a virtual receptionist.",body,"Guides",
         [{"@type":"CollectionPage","url":DOMAIN+"/guides/","name":"Top Dispatch guides","hasPart":[{"@type":"Article","headline":g["title"],"url":f'{DOMAIN}/guides/{g["slug"]}/'} for g in GUIDES]}],cr)
def guide_page(g):
    path=f'/guides/{g["slug"]}/'
    cr=[("Home","/"),("Guides","/guides/"),(g["h1a"]+" "+g["h1b"],path)]
    ids=[f"s{k}" for k in range(len(g["sections"]))]
    toc="".join(f'<li><a href="#{ids[k]}">{h}</a></li>' for k,(h,_) in enumerate(g["sections"]))
    secs="".join(f'<h2 id="{ids[k]}">{h}</h2>{c}' for k,(h,c) in enumerate(g["sections"]))
    others="".join(f'<a href="/guides/{x["slug"]}/">{x["h1a"]} {x["h1b"]}</a>' for x in GUIDES if x["slug"]!=g["slug"])
    body = hero_sub("book","Guide",g["h1a"],g["h1b"],g["lead"],cr,extra=f'<p class="meta">By the Top Dispatch team · Updated <time datetime="{g.get('updated','2026-10-29')}">{g.get('updated_txt','October 29, 2026')}</time></p>') + \
      answer_box("The short answer", g["answer"]) + \
      f'<article class="article"><div class="narrow prose"><nav class="toc" aria-label="Contents"><b>In this guide</b><ol>{toc}</ol></nav>{secs}{('<h2 id="faq">Frequently asked questions</h2>'+faq_block(g["faqs"])) if g.get("faqs") else ""}<div class="mt-l">{btn("Get matched with a receptionist")}</div></div></article>' + \
      f'<section class="section-tight bg-2"><div class="wrap"><div class="head" style="margin-bottom:24px"><h2 style="font-size:1.6rem">More Guides</h2></div><div class="links">{others}</div></div></section>' + \
      cta("Stop Sending Calls to Voicemail","A dedicated receptionist who knows your trade. Month to month, live in 48 to 72 hours.")
    ld=[{"@type":"Article","headline":g["title"],"description":g["meta"],"url":DOMAIN+path,"mainEntityOfPage":DOMAIN+path,"datePublished":"2026-10-20","dateModified":g.get("updated","2026-10-29"),
         "author":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/"},"publisher":{"@id":DOMAIN+"/#org"},"image":DOMAIN+"/assets/og.png"}]
    if g.get("faqs"): ld.append(faq_ld([(q,re.sub(r"<[^>]+>","",a)) for q,a in g["faqs"]]))
    if g.get("sources"): PAGE_SOURCES[path]=g["sources"]
    _t=g["title"] if len(g["title"])<=60 else g["h1a"]+" "+g["h1b"]
    page(path,_t+(" | Top Dispatch" if len(_t)<=48 else ""),g["meta"],body,"Guides",ld,cr,"article")

# ================= LEGAL =================
def legal(path, name, intro, sections):
    cr=[("Home","/"),(name,path)]
    secs="".join(f"<h2>{h}</h2><p>{p}</p>" for h,p in sections)
    body = hero_sub("shield","Legal",name.split()[0],(" ".join(name.split()[1:])),intro,cr,extra=f'<p class="meta">Last updated <time datetime="2026-10-29">October 29, 2026</time></p>') + f'<article class="article"><div class="narrow prose">{secs}<p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></article>'
    page(path,f"{name} | Top Dispatch",f"{name} for the Top Dispatch website and services.",body,None,None,cr)

def build_legal():
    legal("/privacy/","Privacy Policy","How Top Dispatch collects, uses and protects your information.",[
     ("Information we collect","When you leave your details we collect your name, email, phone number, trade and any message you send. Our website may also collect standard technical data such as browser type and pages visited."),
     ("How we use it","We use your information to respond to your inquiry, provide and improve our services, and send service-related communications. We do not sell your personal information."),
     ("Client data","When you use our services, our staff access your systems only as needed to perform the agreed work, using credentials and permissions you control."),
     ("Sharing","We share information only with service providers that help us operate (for example email and hosting), when required by law, or with your consent."),
     ("Your choices","You can ask us to access, correct or delete your personal information by emailing us. You can opt out of marketing messages at any time."),
     ("Security","We use reasonable administrative and technical safeguards. No method of transmission over the internet is completely secure."),
     ("Changes","We may update this policy and will post the new date at the top of this page.")])
    legal("/terms/","Terms of Service","The terms that apply when you use the Top Dispatch website.",[
     ("Use of this website","By using this website you agree to these terms. The content is provided for general information about our services."),
     ("Services","Services are provided under a separate agreement with each client, which governs scope, fees, notice periods and responsibilities."),
     ("Month-to-month service","Unless your agreement states otherwise, service is month to month and may be cancelled with 30 days' notice."),
     ("No professional advice","Guides on this site are general information, not legal, financial or compliance advice. Consult your own advisor."),
     ("Intellectual property","The Top Dispatch name, logo and website content belong to Top Dispatch and may not be used without permission."),
     ("Limitation of liability","To the extent permitted by law, Top Dispatch is not liable for indirect or consequential losses arising from use of this website."),
     ("Governing law","These terms are governed by the laws of the State of California.")])

def editorial():
    cr=[("Home","/"),("Editorial Policy","/editorial-policy/")]
    secs="".join(f"<h2>{h}</h2>{c}" for h,c in EDITORIAL_SECTIONS)
    body = hero_sub("book","How We Write","Editorial","Policy","How Top Dispatch writes, checks and updates the pages on this site, and where our facts come from.",cr,
                    extra='<p class="meta">Last updated <time datetime="2026-12-17">December 17, 2026</time></p>') + \
           f'<article class="article"><div class="narrow prose">{secs}</div></article>'
    ld=[{"@type":"WebPage","url":DOMAIN+"/editorial-policy/","name":"Editorial Policy","publisher":{"@id":DOMAIN+"/#org"},"dateModified":"2026-12-17"}]
    page("/editorial-policy/","Editorial Policy | Top Dispatch","How Top Dispatch writes, reviews and updates its pages, the sources we use and what we will never publish.",body,None,ld,cr)

def not_found():
    body=f'<section class="hero" style="padding:120px 0"><div class="wrap"><span class="badge">404</span><h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">This page isn\'t on the schedule</h1><p class="lead">The link may be old or mistyped. Try one of these instead.</p><div class="links mt-m"><a href="/">Home</a><a href="/services/">Services</a><a href="/industries/">Industries</a><a href="/pricing/">Pricing</a><a href="/contact/">Leave details</a></div></div></section>'
    page("/404/","Page not found | Top Dispatch","The page you were looking for could not be found.",body)
    _f=OUT+"/404/index.html"; _t=open(_f).read(); open(_f,"w").write(_t.replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">','<meta name="robots" content="noindex,follow">'))
    os.replace(OUT+"/404/index.html", OUT+"/404.html"); os.rmdir(OUT+"/404"); SITEMAP.remove("/404/")

def extras():
    pri = lambda p: "1.0" if p=="/" else ("0.9" if p in ("/services/","/industries/","/pricing/","/contact/") else ("0.8" if p.startswith(("/services/","/industries/")) else "0.6"))
    urls="".join(f"<url><loc>{DOMAIN}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pri(p)}</priority></url>" for p in SITEMAP)
    open(OUT+"/sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(OUT+"/robots.txt","w").write(f"""User-agent: *
Allow: /

# AI search and answer engines are welcome
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
""")
    svc="\n".join(f'- [{s["name"]}]({DOMAIN}/services/{s["slug"]}/): {s["short"]}' for s in SERVICES)
    ind="\n".join(f'- [{i["name"]} answering service]({DOMAIN}/industries/{i["slug"]}/): {i["short"]}' for i in INDUSTRIES)
    gd="\n".join(f'- [{g["title"]}]({DOMAIN}/guides/{g["slug"]}/)' for g in GUIDES)
    faqs="\n".join(f"- Q: {q}\n  A: {a}" for q,a in HOME_FAQ)
    open(OUT+"/llms.txt","w").write(f"""# Top Dispatch

> Top Dispatch places dedicated remote receptionists, dispatchers and back-office assistants from the Philippines with US home service businesses (HVAC, plumbing, electrical, locksmith, roofing, garage door, pest control, cleaning, landscaping, contractors and more). One trained person works your hours inside your software. Flat monthly fee, no setup fees, month to month, live in 48 to 72 hours.

## Key facts
- Founded: 2023
- Headquarters: Beverly Hills, CA 90212, USA
- Team location: Philippines
- Clients: 975+ active US businesses
- Staff experience: 2 to 5 years in appointment setting, dispatch, cold calling or back office
- Onboarding: 48 to 72 hours; clients interview their match first
- Pricing: flat monthly fee by hours and scope; no per-minute charges, no setup fees, 30 days' notice to cancel
- Coverage: client's US time zone; business hours, after hours, weekends or 24/7
- Phone: {PHONE}
- Email: {EMAIL}

## Services
{svc}

## Industries
{ind}

## Buyer guides
- [Outsourced call center services]({DOMAIN}/call-center-services/)
- [24/7 answering service]({DOMAIN}/answering-service/)

## Company
- [About]({DOMAIN}/about/)
- [How it works]({DOMAIN}/how-it-works/)
- [Pricing]({DOMAIN}/pricing/)
- [Why the Philippines]({DOMAIN}/why-the-philippines/)
- [Reviews]({DOMAIN}/reviews/)
- [FAQ]({DOMAIN}/faq/)
- [Contact]({DOMAIN}/contact/)

## Guides
{gd}

## Frequently asked questions
{faqs}
""")
    open(OUT+"/site.webmanifest","w").write(json.dumps({"name":BRAND,"short_name":BRAND,"icons":[{"src":"/assets/logo-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/logo.png","sizes":"512x512","type":"image/png"}],"theme_color":"#1b2350","background_color":"#030616","display":"standalone","start_url":"/"},indent=1))
    open(OUT+"/vercel.json","w").write(json.dumps({"cleanUrls":True,"trailingSlash":True,
      "redirects":[{"source":"/ServicesPage","destination":"/services/","permanent":True},{"source":"/AboutPage","destination":"/about/","permanent":True},
                   {"source":"/ReviewsPage","destination":"/reviews/","permanent":True},{"source":"/FAQPage","destination":"/faq/","permanent":True},
                   {"source":"/IndustriesPage","destination":"/industries/","permanent":True},{"source":"/ContactPage","destination":"/contact/","permanent":True}],
      "headers":[{"source":"/assets/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]},
                 {"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},{"key":"X-Frame-Options","value":"SAMEORIGIN"}]}]},indent=1))

# -*- coding: utf-8 -*-

def landing(path, crumb, icon, badge, h1a, h1b, lead, title, meta, q, ans, sections, table, faqs, cta_h, cta_p):
    cr=[("Home","/"),(crumb,path)]
    secs=""
    for k,(h,body) in enumerate(sections):
        secs+=f'<section class="section{" bg-2" if k%2==0 else ""}"><div class="narrow prose"><h2>{h}</h2>{body}</div></section>'
    body = hero_sub(icon,badge,h1a,h1b,lead,cr,extra=f'<div class="actions">{btn("Get a quote")}<span class="phone">or call <a href="tel:{PHONE_E164}">{PHONE}</a></span></div>') + \
      answer_box(q,ans,FACTS) + secs + \
      f'<section class="section"><div class="wrap"><div class="head"><h2>{table[0]}</h2><p>{table[1]}</p></div>{compare_table()}</div></section>' + \
      f'<section class="section bg-2"><div class="wrap"><div class="head"><h2>Services Included</h2><p>Start with one, add the rest as you grow. All handled by the same dedicated person.</p></div><div class="svc-grid">{"".join(svc_card(s) for s in SERVICES)}</div></div></section>' + \
      f'<section class="section"><div class="wrap"><div class="head"><h2>Industries We Staff</h2></div><div class="links">{"".join(f"<a href=\"/industries/{i["slug"]}/\">{i["name"]}</a>" for i in INDUSTRIES)}</div></div></section>' + \
      f'<section class="section bg-2"><div class="wrap"><div class="head"><h2>Frequently Asked Questions</h2></div>{faq_block(faqs)}</div></section>' + \
      cta(cta_h,cta_p)
    ld=[{"@type":"Service","name":h1a+" "+h1b,"serviceType":crumb,"description":ans,"url":DOMAIN+path,"provider":{"@id":DOMAIN+"/#org"},
         "areaServed":{"@type":"Country","name":"United States"},"audience":{"@type":"BusinessAudience","audienceType":"Small and home service businesses"}},faq_ld(faqs)]
    page(path,title,meta,body,"Services",ld,cr)

def city_page(c):
    path=f'/answering-service/{c["slug"]}/'
    cr=[("Home","/"),("Answering Service","/answering-service/"),(c["city"],path)]
    PAGE_SOURCES[path]=c["sources"]
    secs="".join(f'<section class="section{" bg-2" if k%2==0 else ""}"><div class="narrow prose"><h2>{h}</h2>{b}</div></section>' for k,(h,b) in enumerate(c["sections"]))
    body = hero_sub("phone",f'{c["city"]}, {c["state"]}',"Answering Service",f'in {c["city"]}, {c["state"]}',c["lead"],cr,
        extra=f'<div class="actions">{btn("Get a quote")}<span class="phone">or call <a href="tel:{PHONE_E164}">{PHONE}</a></span></div>') + \
      answer_box(f'Is there a live answering service for {c["city"]} home service businesses?',c["answer"],FACTS) + secs + \
      f'<section class="section"><div class="wrap"><div class="head"><h2>How the Options Compare</h2><p>What {c["city"]} owners weigh up before choosing phone cover.</p></div>{compare_table()}</div></section>' + \
      f'<section class="section bg-2"><div class="wrap"><div class="head"><h2>{c["city"]} Answering Service FAQ</h2></div>{faq_block(c["faqs"])}</div></section>' + \
      cta(f'Get Your {c["city"]} Line Answered',f'Tell us your trade, hours and service area around {c["city"]}. We reply with a flat monthly quote.')
    ld=[{"@type":"Service","name":f'Answering service in {c["city"]}, {c["state"]}',"serviceType":"Telephone answering service","description":c["answer"],"url":DOMAIN+path,
         "provider":{"@id":DOMAIN+"/#org"},"areaServed":{"@type":"City","name":c["city"],"containedInPlace":{"@type":"State","name":c["state_name"]}},
         "audience":{"@type":"BusinessAudience","audienceType":"Home service businesses"}},faq_ld(c["faqs"])]
    page(path,c["title"],c["meta"],body,"Services",ld,cr)

def call_center():
    landing("/call-center-services/","Call Center Services","headphones","Outsourced Call Center",
     "Outsourced Call Center","for Small Businesses",
     "A dedicated call center agent for your business, not a seat in a shared pool. Inbound calls, outbound follow-up and dispatch handled by one trained person in your time zone.",
     "Outsourced Call Center Services for Small Business | Top Dispatch",
     "Outsourced call center services for US small and home service businesses: a dedicated agent for inbound calls, outbound follow-up and dispatch. Flat monthly fee, no contract.",
     "What are outsourced call center services for a small business?",
     "Outsourced call center services let a small business hand its inbound and outbound phone work to an external team instead of hiring in-house. With Top Dispatch, that team is one dedicated, trained agent based in the Philippines who answers in your company name, books and dispatches jobs, makes follow-up calls and works your US business hours for a flat monthly fee.",
     [("Why small businesses outsource their call center",
       "<p>Large companies run call centers because volume justifies it. Small businesses face the same problem at a smaller scale: calls come in while everyone is busy, follow-ups slip and the owner ends up answering the phone at night. Hiring a full-time local employee for the phones is expensive, slow and hard to cover for sickness and holidays.</p>"
       "<p>An outsourced call center solves the coverage problem without the overhead. Traditional providers do this with a pool of agents answering many companies' lines from one script. That works for simple message-taking, but it breaks down when callers need real answers, quotes or a booked appointment.</p>"
       "<p>Top Dispatch takes a different approach. You get one dedicated agent who learns your business, so the service behaves like your own call center team, just located remotely.</p>"),
      ("Inbound and outbound in one role",
       "<p><strong>Inbound:</strong> new-customer calls, existing customers, quotes, bookings, rescheduling, billing questions, after-hours emergencies and overflow when your office line is busy.</p>"
       "<p><strong>Outbound:</strong> estimate follow-up, appointment confirmations, maintenance reminders, reactivating past customers, renewing service plans and commercial prospecting.</p>"
       "<p>Because the same person handles both, they know each customer's history. A follow-up call can reference the quote they gave last Tuesday. A returning customer doesn't have to explain themselves again.</p>"),
      ("Dedicated agent vs. shared call center",
       "<p>A shared call center typically charges per minute or per call, and the agent who answers changes every time. Scripts are generic, and agents can't easily work inside your scheduling software. It suits low volume and simple message-taking.</p>"
       "<p>A dedicated agent costs a flat monthly fee. The same person answers every shift, learns your price sheet and technicians, logs in to your CRM, and can book, dispatch and follow up. For businesses with steady daily calls, this usually delivers far more booked work per dollar.</p>"),
      ("Call center services for small businesses: what to outsource first",
       "<p>Most small businesses don't need to hand over every call on day one. The work that pays back fastest is usually the work that is slipping now. Start there, prove it works, then add more.</p>"
       "<div class=\"table-wrap\"><table style=\"min-width:560px\"><thead><tr><th scope=\"col\">Work</th><th scope=\"col\">Outsource it first when</th></tr></thead><tbody>"
       "<tr><td>Overflow calls</td><td>Your office line rings out or goes to voicemail while staff are busy</td></tr>"
       "<tr><td>Evenings and weekends</td><td>Customers call outside your hours and book with whoever answers</td></tr>"
       "<tr><td>Estimate follow-up</td><td>Quotes go out and nobody calls back to close them</td></tr>"
       "<tr><td>Confirmations and reminders</td><td>No-shows and wasted truck rolls cost you every week</td></tr>"
       "<tr><td>Dispatch and scheduling</td><td>The owner or a technician is running the board from a truck</td></tr>"
       "</tbody></table></div>"
       "<p>Because one dedicated agent handles all of these, you can start with overflow only and widen the role later without changing provider.</p>"),
      ("High volume call center outsourcing for peaks and surges",
       "<p>Home service volume is lumpy. A heat wave, a cold snap, a hailstorm or a new ad campaign can double calls in a day. A traditional high volume call center outsourcing setup spreads those calls across a large shared pool, and quality usually drops when the pool is stretched.</p>"
       "<p>With Top Dispatch, your dedicated agent handles normal volume, and you plan for surges in advance:</p>"
       "<ul><li><strong>Overflow routing:</strong> your phone system rings your office first and forwards to your agent after a set number of rings or when lines are busy.</li>"
       "<li><strong>A priority order:</strong> emergencies and new-customer bookings first, routine questions logged for a same-day callback.</li>"
       "<li><strong>A second agent for the season:</strong> if peaks last for months, add another dedicated agent trained on the same script.</li>"
       "<li><strong>A briefed backup:</strong> someone who already knows your account covers sick days and holidays.</li></ul>"),
      ("Outsourcing vs. hiring an in-house call center employee",
       "<p>Hiring locally looks simple, but the wage is only part of the cost. Before comparing quotes, add up what a full-time phone employee really costs you: wages, payroll taxes, workers' comp, benefits, paid time off, recruiting, training time, a desk or software seat, and cover when they are sick or quit. The <a href=\"https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm\" rel=\"noopener\" target=\"_blank\">BLS profile for customer service representatives</a> is a useful starting point for local wage levels.</p>"
       "<p>An outsourced dedicated agent replaces those line items with one flat monthly fee, and coverage doesn't stop when one person is out. An in-house hire still makes sense when the role needs to be on site, for example handling walk-in customers or a parts counter.</p>"),
      ("How to hire a call center without risk",
       "<ol><li><strong>List your call types.</strong> New bookings, emergencies, quotes, billing, complaints, vendor calls. Note which ones make money.</li>"
       "<li><strong>Share real examples.</strong> A few recorded calls or written examples teach an agent more than a long manual.</li>"
       "<li><strong>Interview the agent</strong> who will actually answer your phones, not just a salesperson.</li>"
       "<li><strong>Start narrow.</strong> Go live on overflow or after-hours first, then add outbound or dispatch once the basics are right.</li>"
       "<li><strong>Review weekly for the first month.</strong> Listen to a sample of calls and adjust the script.</li>"
       "<li><strong>Keep the exit easy.</strong> Month-to-month terms mean you are never locked in if it doesn't work.</li></ol>"),
      ("Call center numbers worth tracking",
       "<p>Judge any call center on outcomes, not activity. These are the numbers to ask for in your regular summary:</p>"
       "<ul><li><strong>Answer rate:</strong> the share of calls answered live, not sent to voicemail.</li>"
       "<li><strong>Abandoned calls:</strong> callers who hang up before reaching anyone.</li>"
       "<li><strong>Booking rate:</strong> the share of new-customer calls that end with a booked job or estimate.</li>"
       "<li><strong>Speed of follow-up:</strong> how quickly callbacks, quotes and messages are handled.</li>"
       "<li><strong>Outbound results:</strong> estimates closed, appointments confirmed and past customers reactivated.</li></ul>"
       "<p>Set your own targets based on your current numbers. The point is to see whether bookings go up after the switch.</p>"),
      ("Home improvement call center work",
       "<p>Remodelers, window and door companies, roofers, solar installers and other home improvement businesses sell through in-home estimates, so the phone job is lead qualification and appointment setting. Your agent confirms the project, address, timeline and decision-makers, books the estimate into your calendar, sends confirmations, and follows up on open quotes. See our <a href=\"/services/appointment-setting/\">appointment setting</a> service and the <a href=\"/industries/contractor-answering-service/\">contractor answering service</a> page for how this works day to day.</p>"),
      ("How to choose a call center partner",
       "<ul><li><strong>Will I have the same agent every day?</strong> Consistency is what lets an agent learn your business.</li>"
       "<li><strong>Can I interview them first?</strong> You should hear the voice that will represent your company.</li>"
       "<li><strong>Will they work in my software?</strong> Booking directly into your system avoids double entry and missed jobs.</li>"
       "<li><strong>How is pricing calculated?</strong> Per-minute pricing rises with volume. Flat monthly pricing doesn't.</li>"
       "<li><strong>Is there a long-term contract?</strong> Month-to-month terms keep the provider accountable.</li>"
       "<li><strong>What happens when the agent is sick?</strong> A briefed backup should cover the line.</li></ul>"
       "<p>Top Dispatch answers yes to the first three, charges a flat monthly fee, runs month to month and provides backup cover.</p>"),
      ("Why our call center agents are in the Philippines",
       "<p>The Philippines has one of the world's largest English-speaking customer service workforces, with deep experience serving American customers. Agents work the Philippine night shift to cover your US day, in Eastern, Central, Mountain or Pacific time. <a href=\"/why-the-philippines/\">More on why the Philippines</a>.</p>")],
     ("How a Dedicated Agent Compares","The four common ways small businesses cover their phones."),
     [("How much does an outsourced call center cost?","Top Dispatch charges a flat monthly fee based on the hours and tasks you need. There are no setup fees or per-minute charges. See <a href=\"/pricing/\">pricing</a> or ask for a quote."),
      ("Is this a shared call center?","No. You get one dedicated agent who works on your account, not a pool of agents answering many businesses."),
      ("Can the agent make outbound calls?","Yes. Follow-ups, confirmations, reminders and reactivation calls can be combined with inbound work."),
      ("What hours can the call center cover?","Your business hours in your US time zone, plus evenings, weekends or overnight if you need them."),
      ("How fast can we start?","Most clients are live in 48 to 72 hours after signing up and interviewing their agent."),
      ("Do you only work with home service businesses?","Home services are our specialty, including HVAC, plumbing, electrical, roofing and more. Tell us about your business and we'll confirm fit."),
      ("Can the agent use our CRM?","Yes. Your agent logs in to your CRM, phone system and scheduling software as a user."),
      ("Is there a contract?","No long-term contract. Service is month to month with 30 days' notice."),
      ("What is an outsourced call center?","An outsourced call center is an outside team that handles a company's inbound and outbound calls instead of in-house staff. With Top Dispatch, that team is a dedicated agent who works only on your account."),
      ("Can you handle high call volumes?","Yes. We set up overflow routing, a priority order for busy days and a briefed backup, and you can add a second dedicated agent for long peak seasons."),
      ("How do I hire a call center for my small business?","List your call types, interview the agent who will answer, start with overflow or after-hours calls, review calls weekly for the first month and choose month-to-month terms."),
      ("Is a call center or an answering service better for a small business?","Most small businesses need inbound answering and booking first. If you also want outbound follow-up, a dedicated agent who does both is usually simpler than two vendors. See our <a href=\"/guides/best-answering-service-for-small-business/\">guide to answering services for small business</a>.")],
     "Get Your Own Call Center Agent","Tell us what you need covered. Interview your match, and go live in 48 to 72 hours.")

EMERG_TRADES = ["hvac-answering-service","plumbing-answering-service","electrician-answering-service","locksmith-answering-service",
 "roofing-answering-service","garage-door-answering-service","contractor-answering-service","security-alarm-answering-service","chimney-answering-service"]
def emergency_by_trade():
    rows = ""
    for slug in EMERG_TRADES:
        ind = next(x for x in INDUSTRIES if x["slug"]==slug)
        nm = "Construction" if slug=="contractor-answering-service" else (ind["name"] if ind["name"].isupper() else ind["name"][0]+ind["name"][1:].lower())
        t, a = ID[slug]["emerg"][0]
        rows += f'<tr><th scope="row" style="white-space:normal"><a href="/industries/{slug}/">{E(nm)} answering service</a></th><td>{E(t)}</td><td>{E(a)}</td></tr>'
    return ("<p>What counts as an emergency depends on the trade. These are typical first rules, taken from the trade pages; you set your own during onboarding.</p>"
            '<div class="table-wrap"><table style="min-width:620px"><thead><tr><th scope="col">Trade</th><th scope="col">Caller reports</th><th scope="col">Your receptionist</th></tr></thead><tbody>'
            + rows + "</tbody></table></div>"
            "<p class=\"mt-s\">Calls that can wait, such as quotes, tune-ups and routine bookings, go into the next open slot without waking anyone.</p>")

def answering():
    landing("/answering-service/","Answering Service","phone","Live Answering, 24/7",
     "24/7 Answering Service","for Small Businesses",
     "Every call answered live by a trained person in your company's name, day, night and weekend. Jobs booked, emergencies dispatched and messages that actually get acted on.",
     "24/7 & Emergency Answering Service | Top Dispatch",
     "A live 24/7 answering service for US small and home service businesses. A dedicated person answers in your name, books jobs and dispatches emergencies. Flat monthly fee.",
     "What is a 24/7 answering service?",
     "A 24/7 answering service answers your business phone live at any hour, so callers reach a person instead of voicemail. Top Dispatch provides a dedicated, trained receptionist who answers in your company name, books appointments into your software, follows your emergency rules after hours and sends you a summary of every call.",
     [("Why live answering beats voicemail",
       "<p>Most callers who reach voicemail don't leave a message. They hang up and call the next business on the list. For service businesses, that next business often gets the job, the review and the repeat customer.</p>"
       "<p>Live answering keeps those callers. A trained person confirms you can help, gives them a next step and books the work, which is what the caller wanted in the first place.</p>"),
      ("Message-taking vs. a receptionist who books",
       "<p>Traditional answering services take a message and pass it on. You still have to call back, by which time the caller may have booked elsewhere.</p>"
       "<p>A Top Dispatch receptionist goes further. They check your service area, quote what you allow, book the slot in your calendar and tell the customer what happens next. Messages are only for the calls that genuinely need you.</p>"),
      ("Business hours, after hours and overflow",
       "<p><strong>Business hours:</strong> your receptionist is your front desk, answering every call and handling bookings and questions.</p>"
       "<p><strong>After hours:</strong> nights and weekends are covered with triage based on your rules. Emergencies reach your on-call tech, and everything else is booked for the morning.</p>"
       "<p><strong>Overflow:</strong> when your office line is busy, calls roll to your receptionist instead of voicemail.</p>"
       "<p>You can choose any combination. See our <a href=\"/services/after-hours-answering/\">after hours answering service</a> for how night calls are handled.</p>"),
      ("Emergency answering service for after-hours calls",
       "<p>An emergency answering service picks up urgent calls at night, on weekends and on holidays, sorts real emergencies from calls that can wait, and reaches your on-call person fast. For trades, that means a burst pipe, a no-heat call or a lockout gets a live voice and a technician on the way instead of a voicemail beep.</p>"
       "<p>Your receptionist works from emergency rules you set: what counts as urgent, the after-hours fee to quote, who is on call and who to try next if they don't answer. Routine requests are booked for the morning, so you are only woken for work that pays.</p>"
       "<p>See how this works trade by trade on the <a href=\"/industries/plumbing-answering-service/\">plumbing</a>, <a href=\"/industries/hvac-answering-service/\">HVAC</a> and <a href=\"/industries/locksmith-answering-service/\">locksmith</a> pages.</p>"),
      ("Emergency calls by trade", emergency_by_trade()),
      ("A night on a 24 hour answering service",
       "<p>Here is how a typical night runs for a home service company with full overnight cover. The times and rules are examples; yours are agreed during onboarding.</p>"
       "<ol><li><strong>6:00 p.m. handover.</strong> The office closes and calls roll to your receptionist. They already have tonight's on-call technician, the backup and the after-hours fee.</li>"
       "<li><strong>8:40 p.m. routine call.</strong> A homeowner wants a quote for a new water heater. It is not urgent, so the receptionist books an estimate for tomorrow and texts the confirmation.</li>"
       "<li><strong>1:15 a.m. emergency.</strong> A caller reports water pouring through a ceiling. The receptionist walks them to the shutoff, quotes the after-hours fee and pages the on-call tech.</li>"
       "<li><strong>1:25 a.m. no answer.</strong> The tech hasn't confirmed within the time you set, so the receptionist calls the backup, then the owner, and keeps the customer updated.</li>"
       "<li><strong>7:00 a.m. morning summary.</strong> You get every call in one list: who called, what they needed, what was booked and what still needs you.</li></ol>"
       "<p>That is the difference between a live answering service and a voicemail box: every caller gets a next step, and you are only woken for work that pays.</p>"),
      ("Temporary, seasonal and overflow answering",
       "<p>Not every business needs a 24/7 answering service all year. Common short-term setups:</p>"
       "<ul><li><strong>Peak season:</strong> extra cover for the first heat wave, the first freeze or storm season, when call volume jumps.</li>"
       "<li><strong>Staff gaps:</strong> while your office manager is on leave or you are hiring.</li>"
       "<li><strong>Overflow only:</strong> your team answers first and busy or unanswered calls roll over.</li>"
       "<li><strong>Nights and weekends only:</strong> your office covers the day and your receptionist covers the rest.</li></ul>"
       "<p>Service is month to month with 30 days' notice, so you can scale up for a season and back down after it. A dedicated receptionist takes 48 to 72 hours to set up and learn your rules, so it suits cover of a month or more. For a single weekend, a shared message-taking service is usually the simpler choice.</p>"),
      ("How much a 24/7 answering service costs",
       "<p>Shared services usually charge per minute or per call, with surcharges for nights, weekends and holidays. A dedicated receptionist is a flat monthly fee for the hours you choose. Our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a> has typical market prices and worked examples by call volume.</p>"),
      ("What to look for in an answering service",
       "<ul><li>A live person, not an automated menu</li><li>Your company name in the greeting</li><li>Ability to book appointments, not just take messages</li><li>Clear emergency rules and on-call paging</li><li>Flat, predictable pricing</li><li>No long-term contract</li></ul>"
       "<p>For a detailed comparison of pricing models, read <a href=\"/guides/answering-service-cost/\">how much an answering service costs</a>. New to answering services? Read <a href=\"/guides/what-is-an-answering-service/\">what an answering service is</a>. Still choosing between providers? Use our guide to <a href=\"/guides/best-answering-service-for-small-business/\">the best answering service for a small business</a>.</p>")],
     ("Answering Service Options Compared","Shared services, AI and in-house staff against a dedicated receptionist."),
     [("What is an emergency answering service?","A live answering service that handles urgent after-hours calls: it decides what is a real emergency using your rules, quotes your emergency fee and pages your on-call technician, while booking routine requests for the next day."),
      ("How much does a 24/7 answering service cost?","Shared services usually bill per minute or per call with after-hours surcharges. Top Dispatch charges a flat monthly fee for the hours you choose, with no per-minute meter."),
      ("Is the answering service really 24/7?","Coverage is built around the hours you choose, up to 24 hours a day, 7 days a week, including holidays."),
      ("Will callers hear my business name?","Yes. Your receptionist answers with your exact greeting."),
      ("Can the answering service book appointments?","Yes. Your receptionist books directly into your calendar or field-service software."),
      ("How are emergencies handled at night?","Your receptionist follows the emergency rules you set and pages your on-call technician only for genuine emergencies."),
      ("Do you charge per minute?","No. Top Dispatch charges a flat monthly fee based on the hours covered."),
      ("Can I use the service only for overflow?","Yes. Calls your office can't answer roll over to your receptionist."),
      ("How do I get messages?","Through a call summary by email or text, and notes in your CRM."),
      ("How quickly can it start?","Most clients are live within 48 to 72 hours."),
      ("Is a 24 hour answering service the same as 24/7?","Usually, yes. Both mean a live person can answer at any hour. Check whether weekends and holidays are included; with Top Dispatch they are part of the hours you choose and covered by the same flat monthly fee."),
      ("What is a live answering service?","A live answering service means a real person answers your calls instead of voicemail or an automated menu. With Top Dispatch that person is a dedicated receptionist who knows your business, books jobs and follows your emergency rules."),
      ("Do you offer a temporary answering service?","Yes. Service is month to month with 30 days' notice, so you can add cover for peak season, staff leave or a busy project and stop afterwards. Setup takes 48 to 72 hours."),
      ("What happens if my on-call tech doesn't answer?","Your receptionist follows your escalation chain, for example a second tech and then the owner, and keeps the customer updated."),
      ("Can you answer emergency calls for any trade?","We staff HVAC, plumbing, electrical, locksmith, roofing, garage door, construction, security, chimney and other home service trades. Each receptionist is trained on the emergency calls of the trade they support.")],
     "Never Send a Caller to Voicemail Again","A dedicated person answers every call in your name. Month to month, live in 48 to 72 hours.")


if __name__=="__main__":
    kw_check()
    open(str(HERE.parent/"KEYWORD-MAP.md"),"w").write(kw_markdown())
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT+"/assets"); [shutil.copy(str(HERE/"assets"/f), OUT+"/assets/") for f in os.listdir(HERE/"assets")]; shutil.copy(str(HERE/"assets"/"favicon.ico"), OUT+"/favicon.ico")
    home(); services_hub(); [service_page(s) for s in SERVICES]
    industries_hub(); [industry_page(i) for i in INDUSTRIES]
    about(); reviews(); faq_page(); contact(); pricing(); how(); why()
    guides_hub(); [guide_page(g) for g in GUIDES]; call_center(); answering(); [city_page(c) for c in CITIES]; build_legal(); editorial(); not_found(); extras()
    print(len(SITEMAP),"pages")
