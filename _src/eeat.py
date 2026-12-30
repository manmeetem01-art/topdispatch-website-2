# -*- coding: utf-8 -*-
"""Trust signals (E-E-A-T): page byline, editorial policy page content, review schema.

Never invent people, credentials, reviews or results here. Bylines credit the team and the
operations review, which is how the content is actually produced and checked.
"""

REVIEW_DATE = ("2026-12-23", "December 23, 2026")   # pages rewritten or re-checked in the Dec 2026 round
PREV_DATE = ("2026-10-29", "October 29, 2026")

# Pages whose content was written or re-checked against current sources in the latest round.
REVIEWED_NOW_PREFIXES = ("/services/", "/industries/")
REVIEWED_NOW = {"/", "/pricing/", "/answering-service/", "/call-center-services/",
                "/guides/answering-service-cost/", "/how-it-works/", "/why-the-philippines/", "/about/"}

BYLINE_PREFIXES = ("/services/", "/industries/", "/answering-service/")
BYLINE_PAGES = {"/pricing/", "/answering-service/", "/call-center-services/", "/how-it-works/",
                "/why-the-philippines/"}


# New pages with their own publish/review date.
NEW_PAGE_DATES = {"/answering-service/houston/": ("2026-12-30", "December 30, 2026"),
                  "/answering-service/las-vegas/": ("2026-12-30", "December 30, 2026"),
                  "/answering-service/los-angeles/": ("2026-12-28", "December 28, 2026"),
                  "/answering-service/chicago/": ("2026-12-28", "December 28, 2026"),
                  "/call-center-services/": ("2026-12-28", "December 28, 2026"),
                  "/industries/pest-control-answering-service/": ("2026-12-28", "December 28, 2026"),
                  "/industries/locksmith-answering-service/": ("2026-12-28", "December 28, 2026"),
                  "/answering-service/atlanta/": ("2026-12-22", "December 22, 2026"),
                  "/answering-service/dallas/": ("2026-12-22", "December 22, 2026"),
                  "/answering-service/phoenix/": ("2026-12-22", "December 22, 2026"),
                  "/answering-service/tampa/": ("2026-12-24", "December 24, 2026"),
                  "/answering-service/orlando/": ("2026-12-24", "December 24, 2026"),
                  "/answering-service/denver/": ("2026-12-24", "December 24, 2026"),
                  "/answering-service/austin/": ("2026-12-24", "December 24, 2026")}


def review_date(path):
    if path in NEW_PAGE_DATES:
        return NEW_PAGE_DATES[path]
    if path in REVIEWED_NOW or path.startswith(REVIEWED_NOW_PREFIXES):
        return REVIEW_DATE
    return PREV_DATE


def wants_byline(path):
    if path in ("/services/", "/industries/"):
        return False
    return path in BYLINE_PAGES or path.startswith(BYLINE_PREFIXES)


def byline(path):
    iso, txt = review_date(path)
    return (f'<section class="section-tight" style="padding:18px 0 0"><div class="wrap"><p class="byline">'
            f'Written by the Top Dispatch team · Reviewed by Top Dispatch operations · '
            f'Updated <time datetime="{iso}">{txt}</time> · '
            f'<a href="/editorial-policy/">How we write and check this page</a></p></div></section>')


def webpage_ld(domain, path, title, desc):
    iso, _ = review_date(path)
    return {"@type": "WebPage", "@id": domain + path + "#webpage", "url": domain + path, "name": title,
            "description": desc, "inLanguage": "en-US", "isPartOf": {"@id": domain + "/#web"},
            "about": {"@id": domain + "/#org"}, "publisher": {"@id": domain + "/#org"},
            "reviewedBy": {"@id": domain + "/#org"}, "lastReviewed": iso, "dateModified": iso}


EDITORIAL_SECTIONS = [
 ("Who writes our pages",
  "<p>Pages on this site are written by the Top Dispatch team: the people who set up and run reception, dispatch and back-office support for US home service companies. "
  "We write about the calls we handle every day, such as no-heat emergencies, burst pipes, lockouts, storm leads and estimate follow-ups, so the examples, intake questions and emergency rules on our pages come from that work.</p>"),
 ("How pages are reviewed",
  "<p>Before a page goes live, our operations team checks that what it describes matches how we actually onboard and run client lines: the intake scripts, emergency rules, software access and pricing model. "
  "Each service and industry page shows the date it was last reviewed. When our process changes, the page changes with it.</p>"),
 ("Where our facts come from",
  "<ul><li><strong>Government and official data</strong>, such as the U.S. Bureau of Labor Statistics for wages, the FTC and FCC for calling and review rules, and agencies such as the CPSC and EPA for safety guidance.</li>"
  "<li><strong>Trade associations</strong> for each industry we serve, such as ACCA, PHCC, NRCA, NPMA, CSIA and NADCA.</li>"
  "<li><strong>Published provider pricing</strong> when we describe market prices for answering services and receptionists. We give ranges, the month we reviewed them, and a note that prices change.</li>"
  "<li><strong>Our own process</strong> for how Top Dispatch works. We describe it plainly and do not claim results we cannot show.</li></ul>"
  "<p>Each page lists its main sources in a \"Sources &amp; further reading\" box. External links open in a new tab.</p>"),
 ("What we will not publish",
  "<ul><li>Invented statistics, made-up case studies or fake reviews.</li>"
  "<li>Medical, legal, tax or financial advice. Where a topic touches compliance, such as outbound calling rules, we point to the official source and suggest checking with your own advisor.</li>"
  "<li>Prices we cannot stand behind. Our own pricing is a flat monthly fee quoted for your hours; we do not publish made-up rate cards.</li></ul>"),
 ("Corrections and updates",
  "<p>If you spot something out of date or wrong, email <a href=\"mailto:support@topdispatchcrm.com\">support@topdispatchcrm.com</a> or call (833) 505-4136. "
  "We review market price ranges and regulatory references at least every six months, and sooner when something changes.</p>"),
]
