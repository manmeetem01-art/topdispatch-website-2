# SEO log

## 2026-10-20
- Rebuilt site (40 pages) in topdispatchcrm.com design; flat file structure for reliable Vercel deploys.
- Deepened all 8 service pages (~1,250 words) and 14 industry pages (~850-1,100 words): playbooks, intake questions, emergency rules, KPIs, extra FAQs.
- New landing pages: /call-center-services, /answering-service.
- Pending (owner): point topdispatchcrm.com to Vercel, Google Search Console + sitemap, Google Business Profile, directory listings.
- Next: guide "How much does a virtual receptionist cost", then city pages for top HVAC/plumbing metros.

## 2026-10-22: Re-audit and fixes
- Competitor research: SERPs for "HVAC answering service", "virtual receptionist cost", "Filipino virtual receptionist" are led by AI-receptionist vendors (Retell, CloudTalk, Rosie, Goodcall), live services (Smith.ai, Ruby, AnswerConnect, AnswerForce, Nexa), Philippine VA agencies (Stealth Agents, OurAssistants) and "best X" listicles. They publish price ranges and comparison tables.
- Added "Sources & further reading" with authoritative external links (BLS, FTC, FCC, CPSC, EPA, SBA, IRS, EF EPI, IBPAP, trade associations) to all service, industry, landing, guide and hub pages, with "Last updated" date.
- Contextual internal links added automatically inside page copy (_src/links.py LINK_MAP), 5-10 per page.
- Pricing page + cost guide: US market cost table (BLS receptionist median $18.27/hr, $38,010/yr, May 2025; published answering-service and AI ranges). Cost guide expanded to ~1,050 words (cost per booked job, price drivers, questions to ask).
- Industry pages: trade-specific service cards instead of the same six on every page. Footer logo alt text.
- CRITICAL still open: topdispatchcrm.com serves the Base44 CRM, while every page canonical points there. Owner must either move the CRM to a subdomain and point the root domain to Vercel, or choose a different domain.
- Next: "Best answering service for HVAC companies (2026)" comparison guide; city pages.

## 2026-10-29: Audit + indexing fix (Option B)
- Audit: site not indexed (site: search returns nothing). Cause: canonicals and sitemap pointed to topdispatchcrm.com, which still serves the Base44 site.
- Switched canonical host to https://topdispatch-website-2.vercel.app (DOMAIN in _src/content.py). Sitemap, robots, llms.txt, OG and schema follow it. When topdispatchcrm.com moves to Vercel: change DOMAIN back, rebuild, add vercel.app -> domain redirect.
- Rewrote copy duplicated from the Base44 site (hero lead, Who We Are on home and About, Why Philippines cards, steps, values, team bios, pricing list).
- Expanded thin pages: About (+how we work), How It Works (+matching, access, after go-live), Why Philippines (+time zone table, concerns), AI vs human guide (+call table, test questions, FCC note, decision guide), hire guide (+cost table, red flags, 30-day scorecard).
- Still open (owner): contact form endpoint empty (leads only via mailto), reviews need verification, Cowork daily task not running, Search Console submission.

## 2026-10-29: Domain live
- Live domain is now https://www.topdispatchusa.com (owner connected it in Vercel). Canonicals, sitemap, robots, llms.txt, OG and schema switched to it.
- vercel.json: 301 redirect from topdispatch-website-2.vercel.app to www.topdispatchusa.com.
- Next: Search Console property in the revealrank Google account, verify, submit sitemap, request indexing for money pages.

## 2026-10-29: Search Console live
- Property https://www.topdispatchusa.com/ (URL prefix) added in the revealrank Google account (Chrome authuser=1, same account as revealrank.com / alhomeservices.us). Verified via HTML meta tag in <head> (keep the tag).
- sitemap.xml submitted: success, 40 pages discovered.
- Indexing requested (priority crawl queue): /, /call-center-services, /answering-service, /services/virtual-receptionist, /services/dispatch, /industries/hvac-answering-service, /industries/plumbing-answering-service, /pricing.
- Next indexing batch (daily quota ~10): remaining services, industries, guides, about, why-the-philippines.

## 2026-12-17: Search Console review + optimisation of highest-impression pages
- GSC (28 Oct to 15 Dec): 40 pages indexed, 1 not indexed (/pricing/ trailing-slash variant; it 301s to /pricing, which is indexed). No manual actions.
- Performance: 13 clicks, 7.38k impressions, avg position 75.6, 359 queries. Brand query "top dispatch" is position 2.6.
- Pages by impressions: /guides/answering-service-cost 2,694 (pos 81) · roofing 847 (80) · contractor 684 (91) · /answering-service 602 (63) · pest control 439 (77) · HVAC 438 (70) · locksmith 287 (74) · AI vs human guide 255 (74).
- Top queries: answering service cost 611, roofing answering service 488, answering service for contractors 426, how much does an answering service cost 304, answering service pricing 245, answering service cost per month 215, answering service for pest control 214, emergency answering service 144 (pos 46), 24/7 answering service 83 (pos 49).
- Changes:
  - Cost guide rewritten around the cost/pricing/per-month queries: new title + H1, direct answer with market ranges, "cost per month" section, worked per-minute examples table, 8 FAQs with FAQPage schema, cited sources (Trillet, OnceHub, CloudTalk, BLS). ~1,720 words.
  - Guide template now supports faqs, sources and a per-guide updated date.
  - All 14 industry pages: new FAQ "How much does a [trade] answering service cost?".
  - Roofing and contractor pages: titles/meta matched to "roofing answering service for roofing companies" and "answering service for contractors".
  - /answering-service: title "24/7 & Emergency Answering Service", new emergency-answering and 24/7 cost sections, 2 new FAQs.
  - Sitemap lastmod is now per page and only changes when that page's content changes (compared with the last commit).
- Backlinks (Ahrefs): DR 0; ~20 referring domains, all spammy numbered .xyz / link-shop domains first seen 31 Oct to 6 Nov. No manual action, so no disavow for now. Real links needed: directories, GBP, trade associations.
- Next: request indexing for changed pages; new guide "best answering service for HVAC companies"; deepen roofing/contractor/pest pages to 1,500 words.
- Deployed fd3aacf (Vercel success) and verified live: all changed pages 200, new titles, FAQ schema present, cost table renders.
- Indexing requested in GSC for: /guides/answering-service-cost, /answering-service, /industries/roofing-answering-service, /industries/contractor-answering-service, /industries/pest-control-answering-service, /industries/hvac-answering-service, /industries/locksmith-answering-service.
- Re-check GSC positions for these pages around 2027-01-07.

## 2026-12-17 (round 2): keyword map + EEAT + content depth, all pages
- **Keyword map:** `_src/kwmap.py` (one primary per page, build fails on duplicates) -> `KEYWORD-MAP.md`. Research: GSC queries + Ahrefs US volumes.
- **Titles/H1/meta re-targeted:** home (H1 now "Virtual receptionists & dispatchers for US home service businesses"; visual hero unchanged), pricing ("virtual receptionist cost"), services hub, industries hub, how-it-works ("outsource receptionist"), why-philippines, virtual receptionist ("for small business"), dispatch ("outsourced dispatch services", HVAC/plumbing dispatcher), after-hours ("after hours answering service"), appointment setting, cold calling, back office, customer support ("customer support outsourcing"), contractor ("contractor & construction"), electrician, cleaning, security, chimney, air duct, med spa, HVAC, plumbing, pest.
- **Keyword coverage:** per-page intro paragraph (`BLURB`) so every primary + secondary appears in copy; verified 41/41 pages.
- **EEAT:** new /editorial-policy page (sources, review process, what we won't publish, corrections); byline "Written by the Top Dispatch team · Reviewed by Top Dispatch operations · Updated <date>" on all service/industry/landing pages; WebPage schema with reviewedBy + lastReviewed; footer link.
- **New content:** each of 14 industry pages has a unique sample call script + "How to choose a [trade] answering service" checklist; services got after-hours comparison table + rules template, VR call flow, dispatcher HVAC vs plumbing, appointment setter scripts, cold-calling compliance (DNC/TSR/TCPA, linked), back office weekly checklist, complaint handling, sample KPI report.
- **Bug fixed:** autolink was turning the brand name "Top Dispatch" into a link to /services/dispatch site-wide.
- Next: industry pages are 1,080-1,475 words; take top-impression ones (roofing, contractor, pest) past 1,500 next. Re-check GSC positions ~2027-01-07.
- Live check OK (titles, H1, bylines, intros, call scripts). Indexing requested: /services/after-hours-answering, /services/dispatch, / (daily quota now used). Request the rest of the re-targeted pages tomorrow: /pricing, /services/virtual-receptionist, /services/customer-support, /industries/plumbing-answering-service, /industries/electrician-answering-service, /why-the-philippines, /editorial-policy.

## 2026-12-17 (round 3): top-impression industry pages past 1,500 words
- Roofing (1,616): first 72 hours after a storm, insurance claim calls, lead-to-contract stage table.
- Contractor (1,500+): qualification scorecard, client updates during a build, subs/inspections/suppliers, after-hours calls.
- Pest control (1,500+): selling recurring plans, termite/real-estate inspections, route density, calls you don't take.
- Locksmith (1,500): up-front pricing (FTC consumer advice linked), verification and licensing, commercial accounts.
- HVAC (1,668): maintenance agreements, peak-season surge plan.
- Live check OK for all 5. Indexing requested: /pricing, /services/virtual-receptionist. Quota exceeded after that. Tomorrow request: /services/customer-support, plumbing, electrician, /why-the-philippines, /editorial-policy, then re-request roofing, contractor, pest, locksmith, hvac (content grew after today's first request).

## 2026-12-18: indexing requests
- Indexing requested (GSC): /services/customer-support, plumbing, electrician, /why-the-philippines, /editorial-policy, roofing, contractor, pest-control, locksmith, hvac. No quota error.

## 2026-12-20: client count updated
- Owner asked: "Active Clients" 153+ -> 975+ everywhere (home stats + badge + CTA, about, reviews page + meta, llms.txt).

## 2026-12-21: new buyer guide
- GSC (28 Oct-19 Dec): 14 clicks, 8.59k impressions, avg position 74.4. Cost guide still top by impressions (3,118, pos 80); Dec 17 changes not yet reflected.
- Indexing from Dec 18 scheduled task: all 10 URLs requested OK.
- NEW: /guides/best-answering-service-for-small-business (1,900 words). Primary "best answering service for small business" (Ahrefs US 2,100/mo, KD 18); secondary "answering service vs call center" (200, KD 0), "answering service for small business" (1,400), "how to choose an answering service". Five-type comparison table, 8-point scorecard, five test calls, questions, red flags (FCC AI-voice ruling linked), in-house vs outsourcing (BLS), 8 FAQs, Article + FAQPage schema.
- Internal links in: cost guide, /answering-service, guides hub, other two guides (related links).
- Live check OK (200, title, H1, table). Indexing requested: new guide, /guides/answering-service-cost, /guides.
- NEW: /guides/what-is-an-answering-service (1,500 words). Primary "what is an answering service" (US 300/mo, KD 0, TP 3,000); secondary "how does an answering service work", "types of answering services", "answering service vs voicemail", "how to set up an answering service". Step-by-step how it works, what it can do, types (links to best-for-small-business guide), vs voicemail, cost (BLS), signs you need one, setup steps, home service section. HIPAA business associate source (HHS). 8 FAQs. Linked from best-for-small-business guide, /answering-service, guides hub.
- Next ideas: "what is a virtual receptionist" (350/mo, KD 0) guide; city pages later (Atlanta 200, Dallas 200, Phoenix 150).
- Live check OK. Indexing requested: /guides/what-is-an-answering-service.

## 2026-12-21: audit (leads + rankings)
- Indexing: 41 indexed, 1 not (/pricing/ slash variant, redirects). Fine.
- GSC queries: only brand + 3 long-tail queries in top 10 (pest control dispatching services 4.2, floor cleaning dispatch 8); everything else position 25-90.
- Ahrefs: DR 0. Only referring domains are spam .xyz (nofollow). Authority is the main ranking blocker, not content.
- Conversion gaps found: lead form only on /contact; no analytics at all (no GA4/Vercel Analytics) so leads can't be measured.
- FIXED: quick quote form (name, phone, email, trade) on 40 pages, trade preselected on industry pages, same FormSubmit endpoint (hidden field form=quick quote). Mobile sticky bar: Call (833) 505-4136 + Get a Quote. Live check OK.
- Needs owner: analytics (GA4 ID or OK to enable Vercel Web Analytics), Google Business Profile, directory listings, real backlinks.

## 2026-12-21: fixes from audit
- Vercel Web Analytics enabled (project topdispatch-website-2) with owner's go-ahead; script on all pages; custom events "Lead" (form success, with form + page) and "Call click" (tel: taps). Custom events may need a Vercel Pro plan to show; page views work on any plan.
- LISTINGS.md: NAP, categories, short/long descriptions, 14 priority directories with links, GBP virtual-address warning, backlink ideas. Live listing URLs go into Organization sameAs.
- Bing Webmaster Tools: site added under revealrankus@gmail.com, verified via msvalidate.01 meta tag. GSC: revealrankus@gmail.com added as (delegated) Owner.
- Bing sitemap submitted (Processing). CLAUDE.md updated with account setup.
- Bing GSC import (revealrankus@, read-only scope): topdispatchusa.com not in list (already verified manually). Imported revealrank.com and alelitefinancing.com on owner's choice; submitted their www sitemaps. Other 5 sites not imported.
- Form check (owner said form not working): both /contact and quick-quote forms deliver to manmeetsingh0177@gmail.com (tests 08:47 and 08:48 IST). Real issue: emails land in Gmail Updates tab and all had the same subject (threaded). Fixed: subject now 'New lead: <name> (<trade>) - <page> - <time>'. Updates-tab filter needs owner OK.

## 2026-12-22: new guide
- NEW: /guides/what-is-a-virtual-receptionist (1,680 words). Primary "what is a virtual receptionist" (US 350/mo, KD 0); secondary "what does a virtual receptionist do" (100/mo), "virtual receptionist vs answering service", "shared vs dedicated virtual receptionist", "how much does a virtual receptionist cost". Sections: definition, daily duties, how it works with phone/software, comparison table (answering service / AI / virtual / in-house), shared vs dedicated, cost (BLS), who benefits, questions to ask, home service section. 8 FAQs.
- Internal links in: /services/virtual-receptionist, what-is-an-answering-service guide, guides hub, related links on other guides.
- Live check OK. Google indexing: quota exceeded (Pacific day not reset) -> one-shot scheduled task 2026-12-22 14:07 IST. Bing URL Submission: all 42 public pages submitted (quota 100/day).
- NEW city page: /answering-service/atlanta (1,700 words). Primary "answering service in atlanta" (target "answering service atlanta", US 200/mo, KD 0); secondary "24/7 answering service for atlanta", "answering service for atlanta contractors". Local detail, all sourced: metro area codes 404/770/678/470/943 (943 since Mar 2022), ITP/OTP + counties service-area check, NWS Peachtree City severe-storm climatology, winter weather Jan-Mar with ice > snow (Georgia Tech), Georgia State Construction Industry Licensing Board divisions. 8 FAQs, Service schema with City areaServed. New city template in _src/cities.py (add cities there). Linked from /answering-service ("Local Answering Service Pages").
- Atlanta page live check OK (200, title, H1, byline, form). Bing: submitted /answering-service/atlanta + /answering-service. Google: one-shot scheduled task 2026-12-22 14:22 IST (after the 14:07 VR-guide task).
- NEW city page: /answering-service/dallas (1,650 words). Primary "answering service in dallas" (target "answering service dallas", US 200/mo, KD 0); secondary "24/7 answering service for dallas", "answering service for dallas contractors". Local detail, sourced: 214/469/972 overlay since 1999 + 945 since Jan 2021, 817/682 Fort Worth side, DFW cities/counties service-area check, North Texas hail, Feb 14-17 2021 winter storm (5.0" at DFW, statewide warnings, NWS FWD), TDLR (ACR + electricians) and TSBPE (plumbers). Atlanta <-> Dallas cross-linked. Listed on /answering-service.
- Dallas live check OK. Bing: Dallas + Atlanta submitted. Google: one-shot scheduled task 2026-12-22 14:37 IST.
- NEW city page: /answering-service/phoenix (1,630 words). Primary "answering service in phoenix" (target "answering service phoenix", US 150/mo, KD 0); secondary "24/7 answering service for phoenix", "answering service for phoenix contractors". Local detail, sourced: 602/480/623 split 1999 -> Valley-wide overlay Sept 2023 (ACC), Arizona MST all year except Navajo Nation, 31 straight days >=110F (Jun 30-Jul 30 2023) + 16 nights >=90F, NWS monsoon Jun 15-Sep 30, Arizona ROC licensing (residential/commercial/dual). Linked to Dallas + Atlanta.
- Phoenix live check OK. Bing submitted. Google: one-shot scheduled task 2026-12-22 14:52 IST.

## 2026-12-23: full audit
- Report: Claude Doc "Top Dispatch SEO audit - December 2026" (https://claude.ai/artifact/UDegJAeN9Gje36c8VqaGVF). No site changes.
- GSC (3 months to 22 Dec): 17 clicks, 9.23k impressions, avg pos 73.6; 41 indexed, 1 crawled-not-indexed. Cost guide 3,267 impr at pos 80. Near page 2: security answering service 29.2, hvac dispatcher 30.8, 24/7 answering service 42.6.
- PageSpeed mobile (home): Perf 99, A11y 94, BP 100, SEO 100. CWV field data: not enough traffic.
- Ahrefs: DR 0; referring domains all nofollow .xyz/.shop spam (Oct 31-Nov 7).
- Found: flat URLs (e.g. /industries-hvac-answering-service) return 200 next to clean URLs (canonical OK, 301 better); /404 returns 200 + index; city pages weakly linked (Phoenix 2 inbound); 2 thin guides (ai-receptionist-vs-human, how-to-hire, ~860 words, no FAQs); 7 industry pages under 1,500 words; testimonials/stats on /reviews need owner verification (FTC 16 CFR 465).
- Top actions: real listings + reviews + list inclusions; verify testimonials; rebuild cost guide; sameAs; 301 flat URLs + noindex /404.
- Query study (same doc, "Query study" + "Page plan from the queries"): 399 queries / 8,783 impr clustered. Weekly impressions 531 (2 Nov) -> 2,049 (14 Dec), avg pos 82.8 -> 69.1. Biggest gaps: contractor/construction (~2,000 US/mo, KD 0-4, page pos 89-93), 24/7 + emergency (800 + 500, pos 42-53), HVAC (900) and plumbing (1,200) head terms get ~0 impressions. Next daily tasks in order: contractor page, /answering-service, HVAC+plumbing exact-anchor links, /services/dispatch, cost guide.

## 2026-12-23: page plan row 1 (contractor / construction)
- /industries/contractor-answering-service deepened to ~2,400 words, 14 FAQs. Title + H1 now "Construction & Contractor Answering Service" (construction 900/mo > contractor 700/mo). New sections: builders and commercial contractors (bid invitations, RFIs, TI), contractor-type table (remodelers, custom builders, commercial GCs, specialty trades, restoration), speed-to-answer (HBR 2011 lead study, JCHS LIRA May 2026: $521-523B, growth to 0.5% by 2027-Q1), answering service vs office manager vs dedicated receptionist (BLS $18.27/hr). 5 new FAQs from GSC queries (construction answering service, call center for construction, bids/RFIs, 24/7, specialty trades).
- Keywords: primary contractor answering service; secondary construction answering service, answering service for contractors, general contractor answering service, answering service for construction companies, call center for construction.
- Internal links in: "Construction answering service" anchor on all 13 other industry pages (Other Trades row) + in-text link on roofing page.
- Live check OK (200, title, new sections render). Google indexing requested.
- Next: page plan row 2 (/answering-service: 24/7 + emergency).

## 2026-12-23: page plan row 2 (/answering-service)
- /answering-service now ~2,200 words, 15 FAQs. New sections: "Emergency calls by trade" (table built from deep_industries emerg rules, 9 trades, each linked with "<Trade> answering service" anchor, incl. HVAC + plumbing for row 3), "A night on a 24 hour answering service" (6pm handover to 7am summary, escalation ladder), "Temporary, seasonal and overflow answering" (month to month, 48-72h setup, honest note that a single weekend suits a shared service).
- 5 new FAQs from GSC wording: 24 hour vs 24/7, live answering service, temporary answering service, on-call tech no answer, emergency calls by trade.
- Keywords: primary 24/7 answering service; secondary emergency answering service, 24 hour answering service, live answering service, 24 hour phone answering service, temporary answering service.
- Live check OK (200, sections render). Google indexing requested.
- Next: row 3 (HVAC + plumbing exact-anchor links, after-hours HVAC section) and row 4 (/services/dispatch).

## 2026-12-23: page plan rows 3 + 4 (HVAC, plumbing, dispatch)
- HVAC page (~1,950 words): new "After-hours HVAC answering service" (target hvac after hours answering service, 350/mo) and "HVAC answering service or HVAC dispatcher?" sections.
- Plumbing page (~1,760 words): new "After-hours plumbing calls: what goes out tonight and what waits" (table) and "Plumbing answering service or plumbing dispatcher?".
- Exact-anchor links "HVAC answering service" / "plumbing answering service" added: homepage intro, what-is-an-answering-service guide, best-for-small-business guide, /answering-service emergency table (row 2). City pages and /services/dispatch already had them.
- links.py LINK_MAP: exact phrases first (HVAC/plumbing/construction/contractor answering service, dispatch answering service, outsourced dispatch) so autolinks use keyword anchors.
- /services/dispatch (~1,930 words, 11 FAQs): new "Dispatch answering service: phones and board in one seat", "After-hours dispatch service"; H2 renamed "HVAC and plumbing dispatch services: what changes"; 3 FAQs (dispatch answering service, after-hours dispatch, HVAC/plumbing dispatch). Secondary keywords added: dispatch answering service, after hours dispatch service, hvac dispatch service, plumbing dispatch service.
- Live check OK. Google indexing requested: HVAC, plumbing, /services/dispatch.
- Next: row 5 (rebuild /guides/answering-service-cost).

## 2026-12-23: page plan row 5 (cost guide rebuild)
- /guides/answering-service-cost: ~2,590 words, 11 FAQs, updated 23 Dec. Title "Answering Service Cost in 2026: Per Month, Minute & Call".
- Prices re-sourced to OnceHub (checked Dec 2026): live $99-$395/mo for 50-100 min, $350-$720/200 min, $975-$1,725/500 min, ~$1.95-$5.00/min in bundle, overage $1.49-$5.40/min, $8.50-$11.50/call; VR $130-$350 entry, $400-$1,200+ at 100-200 calls; AI $25-$300/mo, $0.07-$0.29/min, $0.70-$3.00/call. Old "$50-$300" and "$0.70-$2.00/min" claims were not supported by the cited sources and are replaced site-wide (MARKET_TABLE on /pricing + 2 guides, best-for-small-business, what-is-an-answering-service, virtual receptionist guide).
- New: price-band table, per-call worked examples, interactive cost calculator (main.js [data-costcalc]: per-minute, per-call, cost per booked job), peak-season (heat wave) section, how to lower your answering service cost; 3 FAQs (average cost, AI answering cost, how to lower cost).
- Live check OK (calculator works). Google indexing requested: cost guide, /pricing.
- Page plan rows 1-5 done today. Next: row 6 (roofing FAQs + links), row 7 (/services/virtual-receptionist "outsource receptionist").

## 2026-12-23: page plan rows 6 + 7 (roofing, virtual receptionist)
- Roofing (~2,020 words, 13 FAQs): new "Residential vs. commercial roofing calls" section; 4 FAQs (answering service for roofing companies, roofing call center after hail, after-hours for roofers, roofers who also do siding/remodels). Secondary keywords + "answering service for roofing contractors", "roofing after hours answering service". Links in: contractor page table, LINK_MAP phrase "roofing answering service".
- Virtual receptionist (~2,300 words, 12 FAQs): "How to outsource your receptionist without losing control" (5 steps), "Remote receptionist service vs. hiring locally" (BLS); 3 FAQs (should I outsource, how to outsource, live remote receptionist). Secondary + "live remote receptionist", "outsourced receptionist".
- Live check OK. Google indexing: quota exceeded after 9 requests today; roofing + /services/virtual-receptionist still to request (scheduled task was blocked by auto mode, needs owner OK or next session).

## 2026-12-23: AI vs human receptionist guide (thin guide from audit)
- GSC: page 319 impr, pos 74.8; queries "ai receptionist vs human receptionist" 139 impr (pos 79.6), "ai vs human receptionist" 85 (74.2).
- /guides/ai-receptionist-vs-human-receptionist: 867 -> ~2,090 words, 0 -> 8 FAQs (FAQPage schema), updated 23 Dec. New title "AI Receptionist vs Human Receptionist: Cost, Calls & Fit", new meta.
- New sections: what an AI receptionist is; cost comparison 2026 (OnceHub Dec 2026: AI $25-$300/mo, $0.07-$0.29/min, $0.70-$3.00/call; live $99-$395 for 50-100 min; VR from $130-$350; BLS $18.27/hr) with option table; hidden costs of AI; three hybrid setups (table); 30-day test plan.
- Keywords: primary ai receptionist vs human receptionist; secondary should i hire a receptionist or use ai, ai vs human receptionist, ai receptionist cost.
- Sources: OnceHub, BLS, FCC 24-17 declaratory ruling (AI voices under TCPA), FCC robocalls guide.
- Internal links in: /services/virtual-receptionist (new in-text link); already linked from home, pricing and 5 guides.
- Next: how-to-hire guide (~930 words, 0 FAQs) is the last thin guide; then garage door (1,345) and security alarm (1,242, pos 29 for "security answering service").
- Live check OK (200, title, 13 H2 sections, 1 H1). Page already indexed; Request indexing: quota exceeded today (retry tomorrow with roofing + /services/virtual-receptionist).

## 2026-12-23: how-to-hire guide (last thin guide from audit)
- /guides/how-to-hire-a-virtual-receptionist: ~930 -> ~2,210 words, 0 -> 8 FAQs (FAQPage schema), updated 23 Dec. Title "How to Hire a Virtual Receptionist: Steps, Questions & Cost" (was 64 chars), new meta.
- New sections: where to hire (shared service vs freelancer vs managed dedicated, table), skills to look for, interview questions + 3 role-plays (emergency, complaint, price question), copy-ready job description, data access & security checklist (FTC guide), hiring from the Philippines (UTC+8, no DST, night shift; EF EPI, IBPAP), day-by-day week-one plan.
- Keywords: primary how to hire a virtual receptionist; secondary hire a virtual receptionist, virtual receptionist checklist, virtual receptionist interview questions, virtual receptionist job description.
- Sources: OnceHub, BLS, FTC, EF EPI, IBPAP. Internal links in: /services/virtual-receptionist (new); already linked from 5 guides + hub.

## 2026-12-23: security alarm + garage door pages (under 1,500 words in audit)
- GSC: "security answering service" pos 29.2 (51 impr; US 40/mo), "garage door answering service" 88 impr pos 72.4.
- Security alarm page: 1,242 -> ~1,760 words, 9 -> 12 FAQs. New: calls we handle vs central station (table: signals, accidental alarms, trouble codes, quotes, moves/cancellations), false alarms and verification (TMA standards), commercial accounts + fire alarm inspections (NFPA 72), protecting RMR with a retention script. FAQs: what is a security answering service, reducing false alarms, fire alarm inspections. Source + NFPA 72.
- Garage door page: 1,345 -> ~1,825 words, 9 -> 12 FAQs. New: caller safety rules (springs, off-track doors), entrapment protection under 16 CFR 1211 (photo-eye check), same-day capacity booking, install quote intake (size, insulation, opener, wind-rated doors in hurricane areas), commercial overhead doors. FAQs: broken spring advice, same-day repairs, new door quotes. Source + eCFR 16 CFR 1211.

## 2026-12-23: technical fixes from audit
- 301 redirects from every flat file URL to its clean URL (e.g. /industries-hvac-answering-service -> /industries/hvac-answering-service), 31 redirects generated in flatten.py from the rewrite list. Clean URLs still served via rewrites (redirects only match the incoming URL).
- 404 page: robots noindex,follow (was index).

## 2026-12-23: /services/after-hours-answering (biggest untapped keyword)
- Ahrefs US: "after hours answering service" 2,300/mo, KD 7 (largest volume of any keyword we target), but the page was not in GSC's top pages. Other volumes checked: answering service for small business 1,400 (KD 20), answering service for plumbers 250 (KD 2), dispatch software for small business 250 (KD 15).
- Page deepened 1,647 -> ~2,400 words, 8 -> 12 FAQs. New sections: after hours answering service cost (OnceHub Dec 2026 ranges, surcharges, cost-per-booked-night-job worked example), coverage windows table (evenings, overnight, weekends, holidays, storm surges), how to forward calls after hours (scheduled, no-answer/busy, manual), sample morning report. FAQs: cost, what counts as after hours, keep your number, worth it for a small business. Source + OnceHub.
- Exact-anchor links "after hours answering service": all 14 industry pages, /answering-service, AI vs human guide; LINK_MAP now prefers the full phrase. 19 pages carry the exact anchor.

## 2026-12-23: plumbing page ("answering service for plumbers")
- Ahrefs US: answering service for plumbers 250/mo, KD 2; best answering service for plumbers 80/mo. GSC: plumbing page 208 impr, pos 77.3; head terms near 0 impressions.
- /industries/plumbing-answering-service: 1,782 -> ~2,450 words, 9 -> 12 FAQs. New: what an answering service for plumbers needs to do by company size (table: owner-operator, 2-5 trucks, 6+), price questions (trip charge, flat rate, estimate visits), water heater / sewer / repipe lead intake (DOE water heater guide), commercial and property management calls (work orders, NTE). FAQs: best answering service for plumbers, quoting prices, water heater and sewer leads. Source + DOE.
- Exact-anchor link "answering service for plumbers" added on /answering-service/atlanta (frozen pipes paragraph).

## 2026-12-23: cleaning, landscaping, med spa pages (under 1,500 words in audit)
- Ahrefs US: med spa receptionist 200/mo (KD 0), landscaping answering service 90, answering service for cleaning companies 70, lawn care answering service 40, med spa answering service 40. Air duct and chimney ~0, left as is.
- Cleaning (1,294 -> ~1,730 words, 12 FAQs): quoting on the first call (pricing model table), one-time to recurring, commercial/janitorial leads, short-term rental turnovers.
- Landscaping (1,230 -> ~1,620, 12 FAQs): seasonal contracts by phone, rain days and route changes, design/install leads, lawn care + irrigation + snow (lawn care answering service).
- Med spa (1,230 -> ~1,640, 12 FAQs): what a med spa receptionist does (med spa virtual receptionist), consultations/packages/memberships, clinical questions + privacy (HHS HIPAA Privacy Rule, BAA where required), no-shows and late cancellations. Source + HHS.

## 2026-12-23 (evening): city page internal links (audit: Phoenix had 2 inbound links)
- Footer: new "Cities" list (Atlanta, Dallas, Phoenix answering service) on every page.
- All 14 industry pages: new row "<Trade> Answering Service by City" linking each city page with trade + city anchors (e.g. "HVAC answering service in Atlanta, GA").
- Each city page now has ~46 internal links in (was 2-6). New cities added to _src/cities.py get these links automatically.
- Live check OK (city row + footer Cities). Google indexing for the 10 pages updated 23 Dec (after-hours, roofing, VR, AI guide, how-to-hire, security, garage door, cleaning, landscaping, med spa): one-shot scheduled task 2026-12-24 14:07 IST.

## 2026-12-24: city pages Tampa + Orlando
- Ahrefs US (24 Dec): answering service tampa 200, orlando 200, denver 150, austin 150, los angeles 100, chicago 90, las vegas 90, houston 90 (KD 31); trade+city terms (e.g. hvac answering service atlanta) = 0, so no trade+city pages. "answering service vs call center" 200/KD 0 already covered in best-for-small-business guide.
- NEW /answering-service/tampa (1,620 words): 813 + 656 overlay (Feb 2022), 727 Pinellas, Hillsborough/Pinellas/Pasco service-area check, hurricane season Jun 1-Nov 30 (peak mid-Aug to late Oct), Helene + Milton 2024, long AC season, DBPR CILB certified vs registered + Electrical Contractors' Licensing Board.
- NEW /answering-service/orlando (1,580 words): 407/689 (2019)/321, Orange/Seminole/Osceola/Lake, property managers + short-term rental owners as callers, storms (Ian/Nicole 2022, Milton 2024, afternoon thunderstorms), new subdivisions + builder warranty calls, DBPR licensing.
- Keywords: primary "answering service in tampa/orlando"; secondary "24/7 answering service for <city>", "answering service for <city> contractors". Tampa <-> Orlando cross-linked; footer Cities + industry-page city rows pick them up automatically (48 inbound each).
- Live check OK (Tampa + Orlando 200, title, H1, byline, form). Bing URL Submission: 18 URLs (Tampa, Orlando + pages updated 23 Dec). Google: Tampa + Orlando one-shot scheduled task 2026-12-25 14:07 IST (24 Dec quota goes to the 10 pages updated 23 Dec).

## 2026-12-24 (2) — Denver + Austin city pages
- New: /answering-service/denver/ (primary "answering service in denver", Ahrefs US 150/mo) and /answering-service/austin/ (primary "answering service in austin", 150/mo). Secondaries: "24/7 answering service for <city>", "answering service for <city> contractors".
- Denver local detail: 303/720/983 overlay (983 live June 17, 2022), Front Range hail season mid-April to mid-August, winter no-heat/frozen pipes, Colorado licensing split (DORA for plumbers/electricians; HVAC, roofing, GC licensed locally, Denver CPD).
- Austin local detail: 512/737 (737 overlay July 2013), "Flash Flood Alley" spring storms, Jan–Feb 2023 ice storm (Austin Energy restored 373,000+ customers), Feb 2021 storm, summer AC triage, TDLR/TSBPE, sample call script.
- Sources cited on page (denvergov.org, DORA, Denver7, NWS, austintexas.gov, TDLR, TSBPE). Auto-linked from /answering-service, footer Cities and all 14 industry pages (50 inbound each).
- Indexing: Bing submitted; Google scheduled for Dec 26 (Dec 24/25 quota already used by other scheduled tasks).
- Next: Los Angeles / Chicago / Las Vegas / Houston city pages, or a "how to choose an answering service" guide (150/mo).

## 2026-12-28: pest control + locksmith pages (high impressions, not deepened in the 23 Dec round)
- GSC (3 months to 26 Dec): site 11.9k impr, 20 clicks, avg pos 70.9. Pest control page 514 impr pos 77.1 ("answering service for pest control" 248/87.4, "pest control answering service" 146/74.4). Locksmith page 346 impr pos 73.5 ("locksmith answering service" 167/68.4, "answering service for locksmiths" 139/83.5). Biggest pages (cost guide 3,631, /answering-service 1,575, roofing 1,048, contractor 713, HVAC 651) were all deepened on 23 Dec, so left alone.
- Pest control: 1,678 -> ~2,200 words, 9 -> 12 FAQs. New: busy-season call handling (spring rush, fall rodents/renewals, priority order), pesticide safety questions + applicator certification (EPA, state lead agencies, NPIC), commercial accounts (food areas, audits, authorised contacts). FAQs: what is a pest control answering service, cost, pesticide safety questions.
- Locksmith: 1,656 -> ~2,150 words, 9 -> 12 FAQs. New: answer speed + arrival windows by zone, automotive lockouts and key programming intake (key types, VIN, proof of ownership), licensing (ALOA: 13 states as of Jan 2025) + Google Advanced Verification for locksmiths. FAQs: what is a locksmith answering service, answer speed, car key/transponder calls.
- Sources added: EPA applicator certification, NPIC, ALOA legislation, Google Advanced Verification policies. Byline review date 28 Dec on both pages.
- Live check OK (both 200, new sections, 12 FAQs, 28 Dec byline). Google Request indexing done for both (28 Dec); Bing URL Submission done.
- Next: call-center-services (364 impr, pos 53) and "24/7 answering service" (273 impr, pos 42) / "emergency answering service" (207, pos 53) — check which page ranks and strengthen it.

## 2026-12-28 (2): /call-center-services + emergency anchor links
- GSC (3 months): "24/7 answering service" 273 impr pos 42.1 and "emergency answering service" 207 impr pos 52.9 both rank /answering-service (already 2,247 words, 15 FAQs, keyword in title) -> no content change there; added internal links instead.
- /call-center-services: 364 impr pos 53.1; queries "call center services for small businesses" 43/51.2, "outsource call centre" 29/39.1, "high volume call center outsourcing" 20/40.6, "hire a call center" 10/33.6, "outsource home improvement call center" 14/68.
- Page deepened 1,432 -> ~2,285 words, 8 -> 12 FAQs. New: what to outsource first (table), high volume call center outsourcing (overflow routing, priority order, second agent, backup), outsourcing vs in-house hire (full cost list, BLS link), how to hire a call center (6 steps), call center numbers to track, home improvement call center work. FAQs: what is an outsourced call center, high volumes, how to hire, call center vs answering service. Secondaries added: high volume call center outsourcing, hire a call center. Byline 28 Dec.
- Internal links: exact anchor "emergency answering service" -> /answering-service on the 9 emergency-trade pages (HVAC, plumbing, electrician, locksmith, roofing, garage door, contractor, security, chimney) under Sample Emergency Rules. LINK_MAP: + "emergency answering service", + "call center services for small business". Exact anchors "outsourced call center" (cost guide) and "call center services for small business" (best-for-small-business guide).
- Live check OK (call center 200 with new sections; HVAC page shows emergency anchor; cost guide shows outsourced call center anchor). Google Request indexing: /call-center-services done; quota exceeded on the next URL (trade pages only gained one link line, left to normal recrawl). Bing: 11 URLs submitted (call center, 9 emergency-trade pages, 2 guides).
- Next: Los Angeles / Chicago / Houston / Las Vegas city pages (90-100/mo each) or "how to choose an answering service" guide (150/mo).

## 2026-12-28 (3): city pages Los Angeles + Chicago
- "how to choose an answering service" guide dropped: it is already a secondary of /guides/best-answering-service-for-small-business, so a new page would cannibalise it.
- NEW /answering-service/los-angeles (~1,580 words, Ahrefs US 100/mo): 213/323 overlay (2017) + 738 (CPUC approved 2023), 310/424, 818/747, 626, 562; service-area checks across LA County; Palisades + Eaton fires (Jan 7, 2025; Cal Fire 16,000+ structures destroyed) and rebuild/smoke calls; inland heat waves; CSLB licensing (C-20, C-36, C-10, C-39; license needed unless no permit, no employees and under $1,000).
- NEW /answering-service/chicago (~1,640 words, 90/mo): 312/773/872 + suburban codes; city vs suburb service areas; Jan 2019 polar vortex (NWS: -23F on Jan 30, coldest in 34 years); landlord heat complaints (Chicago Heat Ordinance covers homes and workspaces); summer basement flooding; licensing (Chicago DOB general + electrical contractor licenses; Illinois-licensed plumbing contractors also need a Chicago plumbing contractor license); sample no-heat call.
- Keywords: primary "answering service in los angeles/chicago"; secondaries "24/7 answering service for <city>", "answering service for <city> contractors". Auto-linked from /answering-service, footer Cities and 14 industry pages (52 inbound each).
- Live check OK (LA + Chicago 200, content present). Bing URL Submission: both. Google: one-shot scheduled task 2026-12-29 14:07 IST (LA, Chicago, then HVAC, plumbing, roofing for the new emergency anchors); today's quota already used.
- Next: Houston + Las Vegas city pages (90/mo each), or strengthen /guides/best-answering-service-for-small-business around "how to choose an answering service" (7 impr, pos 83).

## 2026-12-30: city pages Houston + Las Vegas
- Index check (URL Inspection, canonical no-slash URLs): Tampa, Denver, Austin, Los Angeles and Chicago are all "URL is on Google". Earlier requests used trailing-slash URLs, which redirect (vercel.json trailingSlash:false); Google followed the redirect, but always use the canonical form without a trailing slash from now on.
- NEW /answering-service/houston (~1,560 words, Ahrefs US 90/mo, KD 31): 713/281/832/346 + 621 (live Jan 23, 2025, NANPA); service-area checks by address since area codes overlay; May 2024 derecho (1M+ outages) and Hurricane Beryl (July 8, 2024; ~2.26M CenterPoint customers lost power, PUCT); humid summers; flooding; TDLR/TSBPE.
- NEW /answering-service/las-vegas (~1,620 words, 90/mo): 702/725; valley service area; record 120F on July 7, 2024 and 7 straight days at 115F+; monsoon storms; pools/water heaters; Nevada State Contractors Board classes C-1 plumbing and heating, C-2 electrical, C-21 refrigeration and AC; sample AC call.
- Keywords: primary "answering service in houston/las vegas"; secondaries "24/7 answering service for <city>", "answering service for <city> contractors". 54 inbound links each.
- Live check OK (Houston + Las Vegas 200, canonical no-slash). Google quota already used today at 10:45 IST; one-shot scheduled task 2026-12-30 14:07 IST for Houston + Las Vegas (canonical URLs). Bing: Houston, Las Vegas + LA, Chicago, Denver, Austin resubmitted with canonical no-slash URLs.
- Next: strengthen /guides/best-answering-service-for-small-business around "how to choose an answering service", or more city pages (Miami 60/mo, San Antonio 30/mo are low; check Ahrefs for other metros first).
