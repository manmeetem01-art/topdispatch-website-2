# -*- coding: utf-8 -*-
"""Second layer of page-specific content (December 2026 round).

IND_EXTRA[slug]: a realistic sample call ("script": list of (speaker, line)), its "outcome",
and "choose": what to check when picking an answering service for that trade.
SVC_EXTRA[slug]: list of (h2, html) sections added to each service page.
All examples are illustrative call flows, not client case studies.
"""

IND_EXTRA = {
"hvac-answering-service": dict(
 script=[("Receptionist","Thanks for calling Summit Heating and Air, this is Joy. How can I help?"),
  ("Caller","Our furnace stopped and it's freezing in here."),
  ("Receptionist","I'm sorry, let's get someone out. Is the furnace running at all, and what does the thermostat show?"),
  ("Caller","Nothing's blowing. The thermostat says 57."),
  ("Receptionist","Is anyone in the home elderly, very young or unwell? And do you smell gas anywhere?"),
  ("Caller","My mom's here, she's 80. No gas smell."),
  ("Receptionist","Thank you. That's a priority call for us. The after-hours visit fee is the one on our sheet, and I can have a technician on the way now. Can I confirm the address and a good cell number?"),
  ("Caller","Yes, go ahead.")],
 outcome="On-call tech paged with system type, indoor temperature and the vulnerable occupant noted; arrival window texted to the caller; job logged in the field-service software for the morning team.",
 choose=["They ask about indoor temperature and vulnerable occupants before booking, not after.",
  "They can tell a tune-up request from a no-heat emergency and route each correctly.",
  "They quote your diagnostic and after-hours fees from your sheet, not a guess.",
  "They can book maintenance-plan visits and spot members who are due.",
  "They work inside your HVAC software (for example ServiceTitan or FieldEdge) rather than emailing messages.",
  "They have a plan for the first cold snap and the first heat wave, when call volume jumps."]),
"plumbing-answering-service": dict(
 script=[("Receptionist","Rivera Plumbing, this is Mark. What's going on?"),
  ("Caller","Water is pouring out under my kitchen sink and it's spreading."),
  ("Receptionist","Okay, first let's stop the water. Do you know where the shutoff valve under the sink is, or the main shutoff for the house?"),
  ("Caller","There's a little valve under the sink."),
  ("Receptionist","Turn it clockwise until it stops. Tell me when the water slows."),
  ("Caller","It stopped."),
  ("Receptionist","Good. Now, is it just that sink, or are other drains backing up too?"),
  ("Caller","Just the sink."),
  ("Receptionist","Then this is a leak repair, not a sewer backup. I have a plumber who can be there between 2 and 4 today. The service call fee is the one we quote on every visit. Shall I book it?")],
 outcome="Damage limited on the call, the job classified as a fixture leak rather than a main-line backup, the right plumber booked with notes, and the customer told the fee and window up front.",
 choose=["They walk callers to the shutoff valve before anything else.",
  "They ask whether it is one fixture or the whole house, so the right truck goes out.",
  "They know your rules for sewer backups, water heaters and gas smells.",
  "They book straight into your plumbing software with the address, access notes and photos requested.",
  "They handle property manager and tenant calls without mixing up who pays.",
  "They can cover holiday weekends, when drain and sewer calls spike."]),
"electrician-answering-service": dict(
 script=[("Receptionist","Bright Line Electric, this is Ana. How can I help you today?"),
  ("Caller","Half my house has no power and the breaker keeps tripping."),
  ("Receptionist","Before anything else: do you smell burning, see smoke or sparks, or feel heat at the panel or any outlet?"),
  ("Caller","No, nothing like that."),
  ("Receptionist","Good. Please don't keep resetting the breaker. Roughly how old is the house, and do you know the panel brand?"),
  ("Caller","About 30 years. I think it says Square D."),
  ("Receptionist","Thank you. I'm marking this as a same-day priority. I can book an electrician for this afternoon, and I'll text you the window and the service call fee now.")],
 outcome="Safety screen done first, the caller told not to keep resetting the breaker, panel details captured for the electrician, and a same-day priority slot booked.",
 choose=["They follow a safety script before scheduling: burning smell, sparks, heat or smoke.",
  "They know when to tell a caller to contact the utility or 911 instead of booking.",
  "They collect panel, home-age and EV charger details so the first visit is productive.",
  "They can coordinate permits and inspection dates, not just service calls.",
  "They separate residential service calls from commercial and tenant-improvement leads.",
  "They handle storm-season outage spikes without sending every call to voicemail."]),
"locksmith-answering-service": dict(
 script=[("Receptionist","KeyPro Locksmith, this is Dana. Are you locked out?"),
  ("Caller","Yes, my keys are in the car and I'm in a parking lot."),
  ("Receptionist","Is anyone, a child or a pet, inside the car?"),
  ("Caller","No, it's just my bag and keys."),
  ("Receptionist","Okay. What's the make, model and year, and the exact location? A store name or cross streets helps."),
  ("Caller","2019 Honda Civic, at the Kroger on Main and 5th."),
  ("Receptionist","Thanks. The lockout price is the one on our list, and the technician will check your ID when they arrive. The closest tech can be there in about 30 to 40 minutes. Shall I send them?")],
 outcome="Child-or-pet check first, vehicle and exact location captured, price and ID check explained, and the nearest technician dispatched while the caller was still on the line.",
 choose=["They answer instantly; lockout callers ring several locksmiths at once.",
  "They ask about children or pets inside before anything else.",
  "They quote your lockout, mileage and after-hours prices from your list.",
  "They explain your ID and proof-of-residence policy before the tech arrives.",
  "They confirm the address is inside your service area before dispatching.",
  "They cover evenings, weekends and holidays, when most lockouts happen."]),
"roofing-answering-service": dict(
 script=[("Receptionist","Crest Roofing, this is Paolo. How can I help?"),
  ("Caller","We had hail last night and I think some shingles are gone."),
  ("Receptionist","Sorry to hear that. Is any water coming inside right now?"),
  ("Caller","Not that I've seen."),
  ("Receptionist","Good. Roughly how old is the roof, and is it asphalt shingle?"),
  ("Caller","About 12 years, shingles."),
  ("Receptionist","Have you opened an insurance claim yet, or would you like the inspection first?"),
  ("Caller","Inspection first."),
  ("Receptionist","Our estimator can inspect tomorrow at 10 or 2. Could you text us a couple of photos in the meantime? I'll send the number now.")],
 outcome="Active leak ruled out, roof age, material and claim status captured, an inspection booked for the estimator and photos requested before the visit.",
 choose=["They separate an active leak from a storm inspection request in the first minute.",
  "They capture roof age, material and insurance claim status on every lead.",
  "They can scale up for the week after a hail or wind storm.",
  "They follow up on unsigned estimates on your schedule.",
  "They log lead source so you know which marketing brings roofing jobs.",
  "They work in roofing CRMs such as AccuLynx or JobNimbus if you use them."]),
"garage-door-answering-service": dict(
 script=[("Receptionist","Door Masters, this is Rico. What's happening with the door?"),
  ("Caller","I heard a loud bang and now the door won't open. My car's inside."),
  ("Receptionist","That bang is often a broken spring. Please don't try to lift the door by hand. Is it a single or double door?"),
  ("Caller","Double."),
  ("Receptionist","Thanks. I can get a technician to you today between 1 and 3. The service call and spring replacement prices are the ones on our sheet; I'll text them to you so you have them in writing.")],
 outcome="Likely broken spring identified, caller warned not to lift the door, door size captured and a same-day repair booked with prices sent by text.",
 choose=["They recognise broken-spring calls and tell callers not to force the door.",
  "They treat a car trapped inside or a door stuck open overnight as same-day work.",
  "They quote spring, opener and service-call prices from your sheet.",
  "They collect measurements and style preferences for new-door quotes.",
  "They route commercial overhead door calls to the right crew."]),
"pest-control-answering-service": dict(
 script=[("Receptionist","Green Shield Pest Control, this is Mia. How can I help?"),
  ("Caller","We keep seeing ants in the kitchen every morning."),
  ("Receptionist","That's common this time of year. Are they small and dark, or larger black ants? And are there children or pets in the home?"),
  ("Caller","Small ones. We have a dog."),
  ("Receptionist","Thank you. Our technician will treat with that in mind and tell you how long to keep your dog out of treated areas. We can do a first treatment this Thursday, and many families then stay on a quarterly plan. Would you like me to explain the plan, or just book the first visit?")],
 outcome="Pest identified at a basic level, pets noted for the technician, first treatment booked and the recurring plan offered without pressure.",
 choose=["They identify the pest and ask about children and pets before booking.",
  "They can explain your recurring plans and sign customers up on the call.",
  "They book re-services under your guarantee terms.",
  "They work in pest software such as PestPac, FieldRoutes or GorillaDesk.",
  "They pass product and safety questions to a licensed technician rather than guessing.",
  "They plan for spring sign-up surges and run renewal calls before plans lapse."]),
"cleaning-business-answering-service": dict(
 script=[("Receptionist","Fresh Start Cleaning, this is Lea. Are you looking for a one-time or a regular clean?"),
  ("Caller","Every two weeks, for a three-bedroom house."),
  ("Receptionist","Lovely. How many bathrooms, and any pets?"),
  ("Caller","Two baths, one cat."),
  ("Receptionist","Thanks. We usually start with a deep clean and then move to the biweekly rate. How will the team get in, will someone be home or is there a code?"),
  ("Caller","There's a lockbox."),
  ("Receptionist","Perfect. I'll quote both from our price list and send them by text, and I can hold next Tuesday morning for the first clean.")],
 outcome="Home size, pets and access captured, deep-clean-then-recurring quote sent and a first slot held for the crew.",
 choose=["They quote from your pricing by bedrooms, bathrooms or square footage.",
  "They collect access details, pets and special requests every time.",
  "They manage crew schedules and reschedules, not just new bookings.",
  "They direct deposits to your secure payment link and never take card numbers by phone.",
  "They follow up for reviews and referrals after completed cleans."]),
"landscaping-answering-service": dict(
 script=[("Receptionist","Oakline Landscaping, this is Ben. How can I help?"),
  ("Caller","I'd like a quote for weekly mowing and a spring cleanup."),
  ("Receptionist","Happy to. Roughly how big is the lot, and is there a gate or a dog we should know about?"),
  ("Caller","Quarter acre, side gate, no dog."),
  ("Receptionist","Thanks. Our estimator can stop by Thursday afternoon. If it rains, I'll call you to move it. Would you also like information on our seasonal contract?")],
 outcome="Lot size and access captured, an estimate visit booked, weather rescheduling explained and the seasonal contract offered.",
 choose=["They can reschedule whole routes around rain and tell every affected customer.",
  "They sign up seasonal contracts and run renewal calls before each season.",
  "They separate maintenance quotes from design-and-install projects.",
  "They handle snow removal sign-ups and storm-day surges if you offer them.",
  "They work in landscaping tools such as Jobber, LMN or Aspire."]),
"contractor-answering-service": dict(
 script=[("Receptionist","Northpoint Builders, this is Grace. How can I help?"),
  ("Caller","We're thinking about redoing our kitchen."),
  ("Receptionist","Great. Is it a full remodel with layout changes, or new cabinets and counters in the same layout?"),
  ("Caller","Full remodel, probably moving the sink."),
  ("Receptionist","Thanks. Do you have a budget range in mind and a timeline you're aiming for?"),
  ("Caller","Around sixty to eighty thousand, hoping to start in spring."),
  ("Receptionist","That's within what we take on. I can book a site visit with our project manager next week, and I'll email a short design questionnaire so the first meeting is productive.")],
 outcome="Scope, budget and timeline qualified on the first call, a site visit booked with the project manager and a questionnaire sent ahead.",
 choose=["They qualify scope, budget and timeline before booking a site visit.",
  "They can coordinate subcontractors, inspections and supplier deliveries.",
  "They send clients regular progress updates from your project notes.",
  "They track change-order communication and log client responses.",
  "They work in construction tools such as Buildertrend, JobTread or Procore.",
  "They keep following up on leads through the slower winter months."]),
"security-alarm-answering-service": dict(
 script=[("Receptionist","Guardian Security, this is Lou. How can I help?"),
  ("Caller","My keypad keeps beeping and says trouble."),
  ("Receptionist","Let's check it together. Is it showing a low battery or a power code?"),
  ("Caller","It says low battery."),
  ("Receptionist","That's usually the backup battery. It isn't an emergency, but it does need replacing. I can book a technician for Friday, or walk you through silencing the beep until then.")],
 outcome="Trouble code identified as non-urgent, beeping silenced with the customer, and a service visit booked with the part noted.",
 choose=["They keep alarm signal monitoring with your licensed central station and say so.",
  "They walk customers through common trouble codes before booking a visit.",
  "They update emergency contacts only after your verification steps.",
  "They follow your retention script on cancellation calls.",
  "They time renewal calls to contract end dates."]),
"chimney-answering-service": dict(
 script=[("Receptionist","Hearth & Flue, this is Tess. How can I help?"),
  ("Caller","Smoke is coming back into the room when we light a fire."),
  ("Receptionist","Please don't use the fireplace again until it's been inspected. Is it wood-burning or gas?"),
  ("Caller","Wood."),
  ("Receptionist","When was it last swept or inspected?"),
  ("Caller","Honestly, not for a few years."),
  ("Receptionist","Then an inspection and sweep is the right first step. I have Wednesday morning or Thursday afternoon. Which works?")],
 outcome="Caller told to stop using the fireplace, appliance type and service history captured, and an inspection and sweep booked.",
 choose=["They tell callers to stop using the fireplace when there's smoke-back or a suspected chimney fire.",
  "They separate routine sweeps from repair, liner and real-estate inspection requests.",
  "They run reminder calls to past customers before burning season.",
  "They quote multi-flue and add-on services from your price list.",
  "They can book dryer vent cleaning if you offer it."]),
"air-duct-cleaning-answering-service": dict(
 script=[("Receptionist","ClearAir Duct Cleaning, this is Jo. How can I help?"),
  ("Caller","How much is it to clean the ducts in my house?"),
  ("Receptionist","It depends on the number of systems and vents. Do you have one HVAC system or two, and roughly how many vents?"),
  ("Caller","Two systems, maybe 18 vents."),
  ("Receptionist","Thanks. I'll quote that from our pricing and text it to you. Any pets or allergy concerns we should know about? And would you like dryer vent cleaning on the same visit?")],
 outcome="Systems and vent count captured, a quote sent from the price list, allergy and pet notes recorded and a related service offered.",
 choose=["They explain your service clearly to callers who are comparing companies.",
  "They quote by system and vent count from your pricing.",
  "They apply current promotions correctly.",
  "They remind past customers when service is due.",
  "They book dryer vent work and commercial jobs per your rules."]),
"medical-spa-answering-service": dict(
 script=[("Receptionist","Lumen Aesthetics, this is Ivy. How can I help?"),
  ("Caller","I'm interested in a consultation for laser treatment."),
  ("Receptionist","Wonderful. Have you visited us before, or would this be your first consultation?"),
  ("Caller","First time."),
  ("Receptionist","Welcome. Our consultations are with one of our licensed providers, who will answer any medical questions. I can book you Tuesday at 4 or Thursday at 11, and I'll email the intake form so it's ready before you arrive.")],
 outcome="New client welcomed, clinical questions left for the licensed provider, consultation booked and intake form sent.",
 choose=["They pass every clinical question to your licensed providers.",
  "They book into your med spa system, such as Boulevard, Zenoti or Vagaro.",
  "They send intake forms and reminders automatically after booking.",
  "They direct deposits to your secure payment link and never take card numbers by phone.",
  "They handle membership renewals and promotion outreach in your brand voice."]),
}

SVC_EXTRA = {
"after-hours-answering": [
 ("After hours answering service vs. the alternatives",
  '<div class="table-wrap"><table style="min-width:620px"><thead><tr><th scope="col"></th><th scope="col">Voicemail</th><th scope="col">Owner\'s cell on call</th><th scope="col">Shared answering service</th><th scope="col" class="us">Dedicated after hours receptionist</th></tr></thead><tbody>'
  '<tr><th scope="row">Live person answers</th><td>No</td><td>When you wake up</td><td>Yes</td><td class="us">Yes</td></tr>'
  '<tr><th scope="row">Knows your trade and prices</th><td>No</td><td>Yes</td><td>From a script</td><td class="us">Yes, trained on your calls</td></tr>'
  '<tr><th scope="row">Separates emergencies from routine</th><td>No</td><td>You decide, every call</td><td>Basic rules</td><td class="us">Your written rules</td></tr>'
  '<tr><th scope="row">Books routine work for the morning</th><td>No</td><td>Rarely</td><td>Often takes a message</td><td class="us">Yes, in your software</td></tr>'
  '<tr><th scope="row">Cost model</th><td>Free, but lost jobs</td><td>Your sleep</td><td>Per minute or call, plus surcharges</td><td class="us">Flat monthly fee</td></tr>'
  '</tbody></table></div>'
  '<p>For prices across the market, see our <a href="/guides/answering-service-cost/">answering service cost guide</a>.</p>'),
 ("How much does an after hours answering service cost?",
  "<p>Most shared answering services sell minute or call bundles and add charges for the hours you need most. Published 2026 list prices put live answering at about $99 to $395 a month for 50 to 100 minutes and $8.50 to $11.50 per call, with overage commonly $1.49 to $5.40 a minute (<a href=\"https://www.oncehub.com/blog/answering-service-cost\" rel=\"noopener\" target=\"_blank\">OnceHub, December 2026</a>). Night, weekend and holiday surcharges are common on top, so ask for them in writing.</p>"
  "<p>A dedicated after hours receptionist is priced differently: a flat monthly fee for the hours you choose, with no per-minute meter. The way to compare the two is cost per booked night job. As a worked example: if you get 60 after-hours calls a month and 15 of them are real jobs, a plan that costs $600 is $40 per booked job. One emergency repair usually covers that several times over. Run your own numbers in our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a>, which has a calculator.</p>"),
 ("Choosing your coverage window: evenings, overnight, weekends and holidays",
  "<p>After hours means different things to different businesses. Pick the windows where you are actually losing calls:</p>"
  '<div class="table-wrap"><table style="min-width:520px"><thead><tr><th scope="col">Window</th><th scope="col">Typical calls</th><th scope="col">Who usually needs it</th></tr></thead><tbody>'
  '<tr><th scope="row">Evenings (close to about 10 p.m.)</th><td>Homeowners calling after work, quote requests, next-day bookings</td><td>Almost every home service business</td></tr>'
  '<tr><th scope="row">Overnight</th><td>Leaks, no heat, lockouts, alarms, doors stuck open</td><td>Emergency trades: plumbing, HVAC, locksmith, restoration, garage door</td></tr>'
  '<tr><th scope="row">Weekends</th><td>A mix of emergencies and people planning projects</td><td>Trades with weekend on-call, and remodelers and roofers who get estimate requests</td></tr>'
  '<tr><th scope="row">Public holidays</th><td>Holiday-load failures: heating, drains, garbage disposals</td><td>Plumbers and HVAC above all</td></tr>'
  '<tr><th scope="row">Storm and peak-season surges</th><td>Many calls at once, mostly urgent</td><td>Roofing, HVAC in heat waves, restoration</td></tr>'
  '</tbody></table></div>'
  "<p class=\"mt-s\">Many owners start with evenings and weekends, then add overnight once they see how many night emergencies were going to voicemail. If you want every hour covered, see our <a href=\"/answering-service/\">24/7 answering service</a>.</p>"),
 ("How to forward your calls after hours",
  "<p>You keep your business number. Calls reach your after hours receptionist in one of three ways, and we help you test whichever you use:</p>"
  "<ul><li><strong>Scheduled forwarding in your phone system.</strong> Most business VoIP systems let you set office hours, and calls outside them ring the after hours line automatically. This is the cleanest setup.</li>"
  "<li><strong>No-answer or busy forwarding.</strong> Calls ring your office first and roll over if nobody picks up within a set number of rings. Good for overflow during the day as well as at night.</li>"
  "<li><strong>Manual forwarding.</strong> You switch forwarding on when you leave and off in the morning. It works, but it is the one most often forgotten, so we only recommend it as a stopgap.</li></ul>"
  "<p>Whichever you choose, make three test calls before your first live night: one emergency, one routine request and one caller outside your area.</p>"),
 ("What your morning report looks like",
  "<p>The value of an after hours answering service shows up at 7 a.m. Instead of a pile of voicemails, you get one summary. A sample, with invented names:</p>"
  "<ul><li><strong>9:42 p.m.</strong> Water heater leaking into garage, Oak Street. Emergency fee quoted and accepted. On-call tech paged 9:45, called customer 9:51. Job in software.</li>"
  "<li><strong>11:15 p.m.</strong> Quote request for a new furnace. Booked estimate for Thursday 10 a.m.</li>"
  "<li><strong>2:08 a.m.</strong> No heat, house at 58°F, no vulnerable occupants. Customer chose first slot in the morning over the emergency fee. Booked 8 a.m.</li>"
  "<li><strong>6:30 a.m.</strong> Caller outside service area. Declined politely, logged.</li></ul>"
  "<p>Each entry is also a job or note in your own software, so nothing depends on someone reading an email.</p>"),
 ("Template: write your after hours rules in ten minutes",
  "<p>Your after hours answering service is only as good as the rules it follows. Fill in these lines and send them to us during onboarding:</p>"
  "<ol><li><strong>Always an emergency:</strong> e.g. active leak, no heat below 55°F with someone vulnerable at home, no power to the whole home, child locked in a car.</li>"
  "<li><strong>Never wake me for:</strong> e.g. quotes, maintenance bookings, billing questions.</li>"
  "<li><strong>After-hours fee to quote:</strong> your emergency rate, and whether it applies on holidays.</li>"
  "<li><strong>On-call order:</strong> who is paged first, second and third, with how long to wait before trying the next person.</li>"
  "<li><strong>Safety script:</strong> what to tell callers who report gas, sparks, smoke or flooding near electrics.</li>"
  "<li><strong>Morning handover:</strong> where the overnight summary goes and by what time.</li></ol>"),
],
"virtual-receptionist": [
 ("How to outsource your receptionist without losing control",
  "<p>Owners who outsource receptionist work usually worry about two things: callers noticing, and losing control of the schedule. Done properly, neither happens. Here is how the switch works with Top Dispatch:</p>"
  "<ol><li><strong>Write down your rules.</strong> Your greeting, service area, prices you allow quoted, emergency rules and who is on call. We turn them into a script you approve.</li>"
  "<li><strong>Interview your match.</strong> You speak to the receptionist before they start, so you know who is answering your phones.</li>"
  "<li><strong>Give them their own logins.</strong> They work in your phone system, calendar and field-service software as a user you control, so you can see every booking and remove access at any time.</li>"
  "<li><strong>Forward the line.</strong> Calls are forwarded from your existing number. Your number, your greeting, your company name.</li>"
  "<li><strong>Review the first two weeks.</strong> Read the daily call summaries, listen to recordings if your phone system keeps them, and adjust the script.</li></ol>"
  "<p>You keep the decisions. The receptionist keeps the phone answered and the calendar full.</p>"),
 ("Remote receptionist service vs. hiring locally",
  "<p>A live remote receptionist does the phone work of a front-desk hire: answers in your name, books jobs, confirms appointments and updates the CRM. What you skip is recruiting, payroll taxes, benefits, office space and finding cover for sick days. The median US receptionist earned $18.27 an hour in May 2025 (<a href=\"https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm\" rel=\"noopener\" target=\"_blank\">BLS</a>), before those extra costs.</p>"
  "<p>A local hire still makes sense if you need someone physically in the office for walk-ins, paperwork or supplier pickups. Many owners do both: a part-time local person for the office and a remote receptionist for the phones, nights and busy seasons. Compare market prices in our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a>, or see how a person compares with software in <a href=\"/guides/ai-receptionist-vs-human-receptionist/\">AI receptionist vs human receptionist</a>. Ready to choose someone? Use our guide on <a href=\"/guides/how-to-hire-a-virtual-receptionist/\">how to hire a virtual receptionist</a>, with interview questions and a job description.</p>"),
 ("What a virtual receptionist for small business actually does all day",
  "<p>For a small home service company, the receptionist's day splits into three kinds of work. <strong>Live calls</strong> come first: new customers, existing customers, vendors and spam. <strong>Booking and updates</strong> follow every call: the job goes into your software with notes, and the customer gets a confirmation. <strong>Quiet-hour tasks</strong> fill the gaps: confirming tomorrow's jobs, calling back open estimates, cleaning up CRM records and answering the shared inbox.</p>"
  "<p>That mix is why a dedicated virtual receptionist often replaces several things a small business pays for separately: an answering service for overflow, an owner who returns calls at night, and admin that piles up on weekends.</p>"),
 ("Sample greeting and call flow",
  "<p>Every client gets a script written with them. A typical small-business flow looks like this:</p>"
  "<ol><li><strong>Greeting:</strong> \"Thanks for calling [Company], this is [Name]. How can I help?\"</li>"
  "<li><strong>Service area check:</strong> ZIP code or town against your list.</li>"
  "<li><strong>Problem and urgency:</strong> two or three trade questions you approve.</li>"
  "<li><strong>Price you allow:</strong> diagnostic fee, trip charge or flat rate.</li>"
  "<li><strong>Booking:</strong> slot, address, access notes, best phone number.</li>"
  "<li><strong>Close:</strong> what happens next and when they'll hear from the technician.</li></ol>"
  '<p>See what this costs on our <a href="/pricing/">virtual receptionist pricing</a> page. New to the idea? Read <a href="/guides/what-is-a-virtual-receptionist/">what a virtual receptionist is and how it works</a>.</p>'),
],
"dispatch": [
 ("Dispatch answering service: phones and board in one seat",
  "<p>A dispatch answering service combines two jobs most small companies split: answering the phone and running the dispatch board. The same person who takes the call checks which technician is closest and free, books the job into your software, and tells the customer when to expect the tech. Nothing is lost in a handoff between an answering service and your office.</p>"
  "<p>It suits companies with two or more technicians where the owner is still the dispatcher. If you only need calls answered and booked, start with a <a href=\"/services/virtual-receptionist/\">virtual receptionist</a> and add dispatch later.</p>"),
 ("After-hours dispatch service",
  "<p>After-hours dispatch follows your on-call rotation. Your dispatcher confirms the caller's emergency against your rules, pages the on-call technician with the address, the problem and the fee quoted, waits for an ETA and texts it to the customer. If the tech doesn't confirm within the time you set, the next person on your escalation list is called.</p>"
  "<p>The job is logged in your field-service software so the morning team sees what happened overnight. For calls that can wait, see <a href=\"/services/after-hours-answering/\">after-hours answering</a>.</p>"),
 ("HVAC and plumbing dispatch services: what changes",
  "<p>The job is the same loop, but each trade sets different priorities.</p>"
  "<p><strong>An HVAC dispatcher</strong> works around seasonal surges. In a cold snap or heat wave, no-heat and no-cool calls with vulnerable occupants jump the queue, tune-ups move to shoulder days, and techs with refrigerant or heat-pump experience get the matching jobs. See our <a href=\"/industries/hvac-answering-service/\">HVAC answering service</a> page for intake questions.</p>"
  "<p><strong>A plumbing dispatcher</strong> works around water damage. Active leaks and sewer backups go first, the right truck matters (drain machine and camera versus a water heater install), and customers are told what to do about the water before the plumber arrives. See our <a href=\"/industries/plumbing-answering-service/\">plumbing answering service</a> page for emergency rules.</p>"
  "<p>Electrical, garage door and locksmith dispatch add their own rules for safety and speed, which we write with you during onboarding.</p>"),
 ("Software our remote dispatchers work in",
  "<p>ServiceTitan, Housecall Pro, Jobber, FieldEdge, Service Fusion, Workiz and most common field-service tools, plus team messaging such as Slack, WhatsApp or SMS. If your board lives in something else, your dispatcher learns it during onboarding.</p>"),
],
"appointment-setting": [
 ("Sample scripts our appointment setters use",
  "<p><strong>Day-before confirmation:</strong> \"Hi, this is [Name] from [Company], confirming your appointment tomorrow between 9 and 11. Will someone be home, and is there a gate code we need?\"</p>"
  "<p><strong>Open estimate follow-up:</strong> \"Hi, it's [Name] from [Company]. [Tech] came out on Tuesday about the water heater. Did you have any questions about the estimate? We have an install slot Thursday if that helps.\"</p>"
  "<p><strong>Maintenance due:</strong> \"Hi, it's [Name] from [Company]. Your annual tune-up is due this month. Would mornings or afternoons suit you better?\"</p>"
  "<p>Scripts are always written with you, in your tone, and never push a customer who says no.</p>"),
],
"cold-calling": [
 ("Compliance basics for outbound calling",
  "<p>Outbound calls in the US are regulated, so our cold calling services run inside your rules:</p>"
  "<ul><li>Work only from lists you are entitled to contact, such as your own customers and opted-in leads.</li>"
  "<li>Check numbers against the <a href=\"https://telemarketing.donotcall.gov/\" rel=\"noopener\" target=\"_blank\">National Do Not Call Registry</a> where it applies, and honour every opt-out immediately.</li>"
  "<li>Follow the <a href=\"https://www.ftc.gov/legal-library/browse/rules/telemarketing-sales-rule\" rel=\"noopener\" target=\"_blank\">FTC Telemarketing Sales Rule</a> on calling hours and disclosures.</li>"
  "<li>Calls are made by a person, not prerecorded or AI voices, which carry their own consent rules under the TCPA.</li></ul>"
  "<p>This is general information, not legal advice. Check your state's rules with your own advisor.</p>"),
 ("Sample reactivation call",
  "<p>\"Hi, this is [Name] calling from [Company]. We serviced your furnace about eighteen months ago and wanted to check in before winter. We have tune-up slots next week. Would that be helpful?\" If the answer is no, the caller thanks them, notes it in the CRM and moves on.</p>"),
],
"back-office-support": [
 ("A weekly back office checklist for contractors",
  "<ul><li><strong>Monday:</strong> invoice last week's completed jobs, send payment reminders for anything past due.</li>"
  "<li><strong>Tuesday:</strong> clean duplicate customers and fill missing contact details in the CRM.</li>"
  "<li><strong>Wednesday:</strong> chase permits, warranty claims and supplier paperwork.</li>"
  "<li><strong>Thursday:</strong> prepare estimates and proposals queued by your team.</li>"
  "<li><strong>Friday:</strong> send review requests for the week's completed jobs and a short admin summary to you.</li></ul>"),
 ("What to keep in-house",
  "<p>Back office support services work best when ownership is clear. Keep bank access, payment approvals, payroll, tax filing and anything that needs your signature with you or your accountant. Your assistant prepares, chases and records; you approve.</p>"
  '<p>See <a href="/pricing/">pricing</a> for how back office work fits into a flat monthly fee.</p>'),
],
"customer-support": [
 ("What to outsource first",
  "<p>Customer support outsourcing goes smoothest when you start with the tasks that follow a clear rule:</p>"
  "<ol><li>After-job check-in calls and review requests.</li><li>Scheduling questions and reschedules.</li><li>Billing questions answered from the invoice record.</li><li>Warranty callbacks within your terms.</li><li>Complaints, once your specialist knows what they can offer without asking you.</li></ol>"),
 ("How a complaint call is handled",
  "<p>Your specialist lets the customer explain without interruption, repeats the problem back, checks the job record and photos, then offers what you have authorised, such as a revisit or a goodwill credit. If the request is outside those limits, the customer is told exactly when they'll hear from you, and you get a short summary. The call is logged so patterns show up in your <a href=\"/services/reporting-analytics/\">weekly report</a>.</p>"),
],
"reporting-analytics": [
 ("Sample weekly report",
  '<div class="table-wrap"><table style="min-width:520px"><thead><tr><th scope="col">Metric</th><th scope="col">This week</th><th scope="col">Last week</th><th scope="col">Note</th></tr></thead><tbody>'
  '<tr><th scope="row">Calls received / answered live</th><td>[ ]</td><td>[ ]</td><td>Missed calls listed by time</td></tr>'
  '<tr><th scope="row">Jobs booked from calls</th><td>[ ]</td><td>[ ]</td><td>By source</td></tr>'
  '<tr><th scope="row">Jobs completed / average ticket</th><td>[ ]</td><td>[ ]</td><td>Per technician</td></tr>'
  '<tr><th scope="row">Open estimates (count / value)</th><td>[ ]</td><td>[ ]</td><td>Oldest flagged</td></tr>'
  '<tr><th scope="row">Cancellations / callbacks</th><td>[ ]</td><td>[ ]</td><td>Reasons where known</td></tr>'
  '</tbody></table></div><p class="muted" style="font-size:.8rem">Template. Your report is built from your own phone system and field-service data.</p>'),
],
}


# Extra long-form sections for the highest-impression industry pages (GSC, Dec 2026).
IND_MORE = {
"roofing-answering-service": [
 ("Residential vs. commercial roofing calls",
  "<p>An answering service for roofing contractors handles two different kinds of caller. Homeowners call about leaks, storm damage and replacement quotes, often with an insurance claim attached. Commercial callers are property managers, facility managers and general contractors asking about maintenance contracts, roof surveys, leak calls on flat roofs and bid invitations.</p>"
  "<p>Your receptionist keeps them apart: residential calls get your inspection and claim script, commercial calls get logged with the property, the decision-maker and any bid date, then routed to your commercial estimator. Roofers who also take on remodels can use the same person as a <a href=\"/industries/contractor-answering-service/\">construction answering service</a>.</p>"),
 ("The first 72 hours after a storm",
  "<p>Storm days decide a roofing company's quarter. Calls arrive faster than any office can return them, and homeowners book whoever answers first. Here is how your receptionist handles the surge:</p>"
  "<ol><li><strong>Triage every call in under a minute.</strong> Active leaks into the home go to the top of the list for a tarp or emergency visit under your rules. Everything else is booked as an inspection.</li>"
  "<li><strong>Fill estimator calendars by area.</strong> Inspections are grouped by neighborhood so your estimators drive less and see more roofs each day.</li>"
  "<li><strong>Capture photos before the visit.</strong> Homeowners are asked to text photos of visible damage, which helps your team prioritise.</li>"
  "<li><strong>Log every lead, even the ones you can't reach this week.</strong> Callers outside your service area or with non-urgent requests are recorded and called back when the surge eases, so nothing is lost.</li>"
  "<li><strong>Send each homeowner a confirmation.</strong> A clear text with the inspection window and your company name builds trust when several contractors are knocking on doors.</li></ol>"),
 ("Insurance claim calls: what gets recorded",
  "<p>Many storm jobs run through insurance, and missing details slow everyone down. On every claim-related call your receptionist records the carrier, claim number if one exists, adjuster name and appointment date, and whether the homeowner wants your estimator at the adjuster meeting. They do not give advice on coverage or what a policy will pay; those questions go to your team or the homeowner's insurer.</p>"),
 ("Tracking a roofing lead from call to contract",
  '<div class="table-wrap"><table style="min-width:560px"><thead><tr><th scope="col">Stage</th><th scope="col">What your receptionist does</th></tr></thead><tbody>'
  '<tr><th scope="row">New call</th><td>Qualifies, records lead source, books the inspection</td></tr>'
  '<tr><th scope="row">Inspection done</th><td>Confirms the estimate was sent and the homeowner received it</td></tr>'
  '<tr><th scope="row">Waiting on insurance</th><td>Checks in after the adjuster visit and logs the outcome</td></tr>'
  '<tr><th scope="row">Estimate open</th><td>Follows up on your schedule, answers scheduling questions, flags objections to sales</td></tr>'
  '<tr><th scope="row">Signed</th><td>Coordinates material delivery and crew dates with the homeowner</td></tr>'
  '<tr><th scope="row">Complete</th><td>Check-in call and review request</td></tr></tbody></table></div>'
  "<p>Because every stage is logged in your CRM, you can see where roofing leads stall and which marketing brings jobs that actually sign. Roofers who also take on remodels and additions can use the same receptionist as a <a href=\"/industries/contractor-answering-service/\">construction answering service</a>.</p>"),
],
"contractor-answering-service": [
 ("A simple lead qualification scorecard",
  "<p>Site visits cost hours. Your receptionist scores every new enquiry on the same four questions before booking one, using thresholds you set:</p>"
  '<div class="table-wrap"><table style="min-width:520px"><thead><tr><th scope="col">Question</th><th scope="col">Good fit</th><th scope="col">Needs review</th></tr></thead><tbody>'
  '<tr><th scope="row">Project type</th><td>Work you want more of</td><td>Small repairs or work you don\'t do</td></tr>'
  '<tr><th scope="row">Budget</th><td>Inside your stated range</td><td>Unknown or well below range</td></tr>'
  '<tr><th scope="row">Timeline</th><td>Matches your availability</td><td>Urgent start you can\'t meet</td></tr>'
  '<tr><th scope="row">Decision-maker</th><td>Owner on the call</td><td>Tenant or third party</td></tr></tbody></table></div>'
  "<p>Good-fit leads get a site visit straight away. Leads that need review go to you with a short summary, and leads that don't fit are thanked and, if you like, referred elsewhere.</p>"),
 ("Keeping clients informed during a build",
  "<p>Most complaints on remodels come from silence, not from the work. Your coordinator sends updates on the rhythm you choose, often weekly, using your project manager's notes: what was done, what happens next, and any decisions the client needs to make. When an inspection moves or a delivery slips, the client hears it from you before they notice it on site.</p>"),
 ("Coordinating subcontractors, inspections and suppliers",
  "<p>A general contractor answering service is also a scheduling desk. Your coordinator confirms subcontractor start dates the day before, books city or county inspections through the process your jurisdiction uses, chases supplier delivery windows, and tells your project lead immediately when something changes. Everything is written into your project management tool, such as Buildertrend, JobTread or Procore, so the field team sees the same schedule as the office.</p>"),
 ("After-hours calls for contractors",
  "<p>Most remodel enquiries arrive in the evening, when homeowners finally have time to research. Your receptionist answers those calls live, qualifies the project and offers site-visit times for the next few days. Genuine emergencies on active jobs, such as water coming through an open roof or a site left unsecured, go to your on-call project lead by the rules you set. Everything else waits in a short morning summary.</p>"),
 ("Construction answering service for builders and commercial contractors",
  "<p>Remodelers mostly hear from homeowners. Builders and commercial contractors get a different mix of calls: bid invitations from owners and general contractors, RFIs and submittal questions from architects, supplier and delivery calls, inspection scheduling, and property managers on tenant-improvement jobs. Your receptionist logs every bid invitation with the bid date, the plans link and the sender, routes RFIs to the project manager you name, and keeps vendor calls away from your estimators.</p>"
  "<p>That is the difference between a message-taking answering service and a construction call center that knows what a bid date is. Technical questions about plans and specifications always go to your team; the receptionist makes sure they reach the right person the same day.</p>"),
 ("Which contractors use it",
  "<p>The same service adapts to the way each kind of contractor gets work. These are the most common setups:</p>"
  '<div class="table-wrap"><table style="min-width:620px"><thead><tr><th scope="col">Contractor type</th><th scope="col">Typical calls</th><th scope="col">What your receptionist does</th></tr></thead><tbody>'
  '<tr><th scope="row" style="white-space:normal">Remodelers (kitchen, bath, basement, additions)</th><td>Design enquiries, budget questions, site-visit requests</td><td>Qualifies scope, budget and timeline, then books the design consultation</td></tr>'
  '<tr><th scope="row" style="white-space:normal">Custom home builders</th><td>Lot and plan questions, selections meetings, warranty requests</td><td>Books consultations, schedules selections and logs warranty items for the superintendent</td></tr>'
  '<tr><th scope="row" style="white-space:normal">Commercial and tenant-improvement general contractors</th><td>Bid invitations, RFIs, property manager and tenant calls</td><td>Logs bid dates, routes RFIs and keeps a call log for each project</td></tr>'
  '<tr><th scope="row" style="white-space:normal">Specialty trade contractors (concrete, framing, drywall, painting, flooring, decks, fencing; roofers see our <a href=\"/industries/roofing-answering-service/\">roofing answering service</a>)</th><td>Scheduling calls from general contractors, homeowner estimates, material deliveries</td><td>Confirms start dates with the GC, books estimates and confirms delivery windows</td></tr>'
  '<tr><th scope="row" style="white-space:normal">Restoration contractors (water, fire, mold)</th><td>Emergency loss calls, insurance adjuster calls</td><td>Triages by your rules, pages the on-call crew and records claim and adjuster details</td></tr>'
  "</tbody></table></div>"),
 ("Why speed to answer wins construction work",
  "<p>Most homeowners contact more than one contractor, and the first one to call back with a real appointment time usually gets the site visit. Research on online sales leads published in <a href=\"https://hbr.org/2011/03/the-short-life-of-online-sales-leads\" rel=\"noopener\" target=\"_blank\">Harvard Business Review</a> found that most companies respond far too slowly, and that leads contacted within the first hour were far more likely to be qualified than leads contacted later.</p>"
  "<p>The market is not growing fast enough to cover slow follow-up. Harvard's Joint Center for Housing Studies <a href=\"https://www.jchs.harvard.edu/press-releases/remodeling-growth-slow-sharply-early-2027\" rel=\"noopener\" target=\"_blank\">projects US remodeling spending of about $521 to $523 billion a year</a>, with growth slowing to 0.5% by early 2027. For most remodelers, more work means winning a bigger share of the calls already coming in, and a live answer is the cheapest way to do that.</p>"),
 ("Answering service, call center or office manager?",
  "<p>Contractors usually compare three options. Here is how they differ for a construction business:</p>"
  '<div class="table-wrap"><table style="min-width:620px"><thead><tr><th scope="col">Option</th><th scope="col">How it works</th><th scope="col">Fits best when</th></tr></thead><tbody>'
  '<tr><th scope="row" style="white-space:normal">Shared answering service</th><td>Agents answer many companies\' lines from a script and take messages, usually billed per minute or per call</td><td>You only need overflow messages and will call every lead back yourself</td></tr>'
  '<tr><th scope="row" style="white-space:normal">In-house office manager</th><td>A local hire answers calls, schedules and handles admin. The median US receptionist wage was $18.27 an hour, about $38,010 a year, in May 2025 (<a href="https://www.bls.gov/ooh/office-and-administrative-support/receptionists.htm" rel="noopener" target="_blank">BLS</a>), before payroll taxes, benefits and cover</td><td>You need someone in the office for walk-ins, paperwork and supplier pickups</td></tr>'
  '<tr><th scope="row" style="white-space:normal">Dedicated remote receptionist (Top Dispatch)</th><td>One trained person answers in your company name, qualifies leads and books into your project software, for a flat monthly fee</td><td>You want every call answered and booked, without adding office payroll</td></tr>'
  "</tbody></table></div>"
  "<p>See typical market prices in our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a>, or how the setup works on our <a href=\"/answering-service/\">24/7 answering service</a> page.</p>"),
],
"pest-control-answering-service": [
 ("Selling recurring plans on the phone, without pressure",
  "<p>Recurring service is where a pest control business makes its margin, and the first call is the best moment to explain it. Your receptionist uses your approved wording: what the plan covers, how often the technician visits, what happens if pests come back between visits, and the price. If the caller wants a single treatment, that is booked without argument. Plan sign-ups and one-time bookings are tagged separately so you can see the conversion rate each week.</p>"),
 ("Termite and real-estate inspection requests",
  "<p>Termite calls need care. Your receptionist asks about mud tubes, damaged wood and swarmers, books an inspection rather than quoting a treatment, and records whether the request is tied to a home sale. For real-estate inspections, they collect the closing date and the agent's contact details so your inspector can meet the deadline. Questions about reports and treatment methods go to your licensed staff.</p>"),
 ("Keeping routes dense",
  "<p>Pest control profit depends on route density: more stops in fewer miles. Your receptionist books new customers onto days when a technician is already in that area, moves re-services onto existing routes where your guarantee allows, and fills cancellations from a waitlist. The result is fewer windshield hours and more treatments per technician.</p>"),
 ("Calls you don't take",
  "<p>Not every pest call fits every company. If you don't handle wildlife removal, bed bugs or commercial food facilities, your receptionist says so politely, refers the caller to a partner if you have one, and logs the request. Over a season those logs show which services your area is asking for, which helps you decide what to add next.</p>"),
 ("What a pest control answering service does when the phones get busy",
  "<p>Most pest control companies have two very different seasons on the phone. In spring and early summer, ants, wasps, termite swarmers and mosquitoes drive a rush of new callers, and every unanswered call goes to the next company on the list. In late fall, rodent calls pick up just as many plans come up for renewal. A pest control answering service is useful in both: it keeps first-time callers from reaching voicemail during the rush, and it gives existing customers a person to talk to about renewals and re-services when the office is quiet.</p>"
  "<p>During a surge, your receptionist follows a priority order you set. New-customer bookings and stinging-insect calls come first, commercial accounts get their agreed response time, and routine questions such as invoice copies or schedule changes are logged for a callback the same day. Nobody is told to call back later.</p>"),
 ("Pesticide safety questions and licensing",
  "<p>Callers often ask whether a treatment is safe for children, pets or someone who is pregnant. Those questions deserve a careful answer, and they shouldn't be answered by guesswork. Your receptionist shares only the safety wording you approve, such as how long to stay out of a treated room or what to do with pet bowls, and passes anything about specific products to your licensed technician or manager.</p>"
  "<p>Pest control is a licensed trade. Applicators are certified by state lead agencies under standards set by the EPA, and <a href=\"https://www.epa.gov/pesticide-worker-safety/how-get-certified-pesticide-applicator\" rel=\"noopener\" target=\"_blank\">many states require all commercial applicators to be certified</a>, not only those using restricted-use products. If a caller asks for your license number, your receptionist gives the details you provide. Callers who want independent information can be pointed to the <a href=\"https://npic.orst.edu/\" rel=\"noopener\" target=\"_blank\">National Pesticide Information Center</a>, which runs as a cooperative agreement between the EPA and Oregon State University.</p>"),
 ("Commercial pest control accounts",
  "<p>Restaurants, food plants, warehouses, schools and property managers usually want scheduled service, written reports and a fast response when someone sees activity. Your receptionist keeps commercial callers separate from residential ones, checks who is authorised to request work for each site, and records the details your technician needs: the exact area, what was seen, and whether an audit or inspection is coming up. Urgent sightings in food areas follow your commercial priority rule rather than waiting for the next route day.</p>"),
],
"security-alarm-answering-service": [
 ("Calls a security answering service handles (and what stays with the central station)",
  "<p>Alarm dealers often worry that an answering service will blur the line with monitoring. It should not. Signal handling, alarm verification and police or fire dispatch stay with your licensed central station. Your receptionist handles everything around it: new install enquiries, service calls, trouble codes, password and contact changes after verification, billing questions, moves and transfers, renewals and cancellations.</p>"
  "<div class=\"table-wrap\"><table style=\"min-width:480px\"><thead><tr><th scope=\"col\">Call</th><th scope=\"col\">Who handles it</th></tr></thead><tbody>"
  "<tr><td>Alarm signal, intrusion, fire or panic</td><td>Central station; caller is told to call 911 if in danger</td></tr>"
  "<tr><td>Accidental alarm, customer wants to cancel dispatch</td><td>Warm transfer to the central station with the account number ready</td></tr>"
  "<tr><td>Trouble beep, low battery, communication failure</td><td>Receptionist walks through your approved steps or books service</td></tr>"
  "<tr><td>New system, cameras, access control quote</td><td>Receptionist qualifies and books a site survey</td></tr>"
  "<tr><td>Moving, transfer, cancellation</td><td>Receptionist follows your retention script and logs the outcome</td></tr>"
  "</tbody></table></div>"),
 ("False alarms, verification and why the phone matters",
  "<p>False alarms cost dealers money and goodwill: many US cities fine repeat false alarms or require some form of verification before police respond. A lot of that problem starts with customers who don't know how to use their system, forgot their passcode or have a failing sensor. A receptionist who books the service call for a repeat trouble zone, resends the user guide and updates call lists after verification reduces the calls that turn into dispatches. The <a href=\"https://tma.us/\" rel=\"noopener\" target=\"_blank\">Monitoring Association</a> publishes the industry's alarm validation and false-alarm reduction standards if you want to align your scripts with them.</p>"),
 ("Commercial accounts and fire alarm inspections",
  "<p>Commercial customers bring steadier revenue and more scheduling: access control changes when staff leave, camera service, and periodic fire alarm inspection and testing under <a href=\"https://www.nfpa.org/codes-and-standards/nfpa-72-standard-development/72\" rel=\"noopener\" target=\"_blank\">NFPA 72</a> where your company provides it. Your receptionist keeps an authorised-contact list per site, books inspections around business hours, confirms access with the property manager the day before and sends reminders when the next inspection is due.</p>"),
 ("Protecting recurring monthly revenue",
  "<p>For an alarm company, the most valuable call is often the one from a customer who wants to cancel. Your receptionist asks why, offers what you allow (a service visit, an equipment upgrade, a plan change or a move transfer), and books the follow-up before the customer hangs up. Every cancellation request is logged with its reason, so you can see whether the problem is price, service or moves, and fix the right thing.</p>"),
],
"garage-door-answering-service": [
 ("Safety rules your receptionist gives on every repair call",
  "<p>Garage door springs and cables are under high tension, and a door that is off track can fall. Before booking, your receptionist tells the caller not to try to release or adjust springs, not to operate a door that is hanging or off track, and to keep children and pets away. If a car is trapped, they explain how your company handles it rather than suggesting a DIY release on a broken spring.</p>"
  "<p>Automatic residential openers sold in the US must have entrapment protection, such as photo-eye sensors, under <a href=\"https://www.ecfr.gov/current/title-16/chapter-II/subchapter-B/part-1211\" rel=\"noopener\" target=\"_blank\">16 CFR Part 1211</a>. When a caller says the door reverses or won't close, your receptionist asks about the sensors first, which often turns a service call into a two-minute fix or a better-prepared visit.</p>"),
 ("Booking same-day repairs without overbooking",
  "<p>Garage door calls are won on speed: the first company that offers a time today usually gets the job. Your receptionist works from your daily capacity rules: how many same-day slots each tech can take, which zip codes they cover and which jobs (broken spring, car trapped, door stuck open) jump the queue. When today is full, the caller is offered the first slot tomorrow and an honest arrival window instead of a promise your techs cannot keep.</p>"),
 ("Turning install enquiries into quotes",
  "<p>New doors and openers are where the margin is, and they need more than a callback. Your receptionist collects what your salesperson needs to quote on the first visit: door width and height, single or double, material and style, insulation and window preferences, opener type, smart-home or battery backup needs, and photos by text. In hurricane-prone areas they ask whether the home needs a wind-rated door, since local building codes may require one. Quotes that are not signed get a follow-up call on the schedule you set.</p>"),
 ("Commercial overhead doors",
  "<p>Commercial customers call about roll-up doors, dock doors, fire doors and gate operators, and a stuck dock door can stop a business. Your receptionist checks who is authorised for each site, records the door type and location, and follows your commercial priority rules, including after-hours dispatch for doors that leave a building unsecured.</p>"),
],
"cleaning-business-answering-service": [
 ("Quoting cleaning jobs on the first call",
  "<p>Cleaning customers want a price before they commit, and the company that gives a clear one first usually wins. Your receptionist quotes from your own pricing, whichever model you use:</p>"
  '<div class="table-wrap"><table style="min-width:520px"><thead><tr><th scope="col">Pricing model</th><th scope="col">What the receptionist asks</th><th scope="col">What the caller gets</th></tr></thead><tbody>'
  '<tr><th scope="row">By bedrooms and bathrooms</th><td>Beds, baths, pets, frequency</td><td>A price on the call, recurring discount explained</td></tr>'
  '<tr><th scope="row">By square footage</th><td>Approximate size, level of build-up, frequency</td><td>A price range, firmed up after the first clean</td></tr>'
  '<tr><th scope="row">Hourly with crew size</th><td>Rooms and tasks, crew size you set</td><td>Estimated hours and total</td></tr>'
  '<tr><th scope="row">Walk-through first</th><td>Address, scope, access</td><td>A booked walk-through, used for commercial and post-construction work</td></tr>'
  '</tbody></table></div>'
  "<p class=\"mt-s\">Anything outside your price sheet, such as heavy build-up, hoarding situations or biohazard, is booked as a walk-through or referred on, never guessed.</p>"),
 ("Turning one-time cleans into recurring clients",
  "<p>A recurring client is worth many times a one-off deep clean. After every one-time or move-out booking, your receptionist uses your approved wording to offer a recurring plan: the frequencies you sell, the discount for each, and how the first clean sets the baseline. They follow up after the first clean, when the client is happiest, and log who said yes, no or not yet so your marketing can see which offers work.</p>"),
 ("Commercial and janitorial enquiries",
  "<p>Offices, medical suites, gyms and retail units buy cleaning differently from homeowners. They want a walk-through, a written proposal, proof of insurance and a schedule that works around opening hours. Your receptionist qualifies the lead (type of facility, approximate size, how often, current provider, decision-maker and timeline), books the walk-through with your estimator and follows up on the proposal on the schedule you set.</p>"),
 ("Short-term rental turnovers",
  "<p>Vacation rental hosts need cleans timed to checkout and check-in, often same-day, often on weekends. Your receptionist books turnovers against the host's calendar, records lockbox or code details and linen instructions, and tells crews about back-to-back stays. When a guest checks out late or a booking changes, they rearrange the crew and let the host know.</p>"),
],
"landscaping-answering-service": [
 ("Selling seasonal maintenance contracts by phone",
  "<p>Landscaping revenue is steadiest when customers sign up for the whole season, not one mow at a time. Your receptionist explains your maintenance programs in your words: what is included each visit, how often crews come, what the season runs from and to, and how billing works. They offer add-ons you sell, such as fertilisation, aeration, mulching and leaf cleanup, and book the start date before the call ends.</p>"),
 ("Rain days and route changes",
  "<p>One rainy Tuesday can push a whole week of routes. Your receptionist follows your rain-day rules: which routes slide a day, which customers get skipped until next week, and what message goes out. Customers are called or texted before they wonder where the crew is, and the board in your software is updated so crews start the next day with the right list.</p>"),
 ("Design and install leads",
  "<p>Patios, retaining walls, lighting and full landscape designs are where the margin is, and they need qualifying before your designer spends an afternoon on site. Your receptionist asks about the project, the property, the rough budget, the timeline and whether there are HOA approvals to get, then books a consultation and sends any information you want the client to see first. Proposals that are not signed get a follow-up call on the schedule you set.</p>"),
 ("Lawn care, irrigation and snow",
  "<p>A lawn care answering service handles treatment programs and the calls that come with them: when the next visit is, what was applied and when it is safe for pets, using only the wording you provide. Irrigation customers get start-ups booked in spring and winterisations in fall. If you plow in winter, your receptionist signs up snow contracts before the first storm and, on storm days, keeps customers updated on when their lot or driveway will be cleared.</p>"),
],
"medical-spa-answering-service": [
 ("What a med spa receptionist does on the phone",
  "<p>A med spa receptionist is part concierge, part scheduler. On a typical day they book consultations and treatments, explain prices and packages from your menu, send intake and consent forms through your booking system, confirm appointments and pre-treatment instructions, fill cancellations from a waitlist and call clients when their next session in a series is due. A med spa virtual receptionist does the same remotely, inside your booking software.</p>"),
 ("Consultations, packages and memberships",
  "<p>Most med spa revenue comes from clients who return: treatment series, memberships and maintenance visits. Your receptionist books the first consultation, makes sure the client knows what happens at it and how long it takes, and offers packages or memberships using your approved wording. After a treatment, they book the next session in the series before the client forgets, and follow up with clients who had a consultation but did not book.</p>"),
 ("Clinical questions and privacy",
  "<p>Your receptionist does not give medical advice. Questions about whether a treatment is suitable, side effects, medications or results go to your licensed providers, using the protocol you set. Post-treatment concerns are passed to your on-call clinical contact straight away.</p>"
  "<p>Client details are handled with care. If your practice is covered by HIPAA, your receptionist works under your policies and a business associate agreement where required. The <a href=\"https://www.hhs.gov/hipaa/for-professionals/privacy/index.html\" rel=\"noopener\" target=\"_blank\">HHS HIPAA Privacy Rule overview</a> explains the basics. Deposits are taken through your secure payment link, never by reading card numbers over the phone.</p>"),
 ("Reducing no-shows and late cancellations",
  "<p>An empty treatment room is lost revenue you cannot get back. Your receptionist confirms appointments ahead of time, explains your cancellation and deposit policy when booking, and keeps a waitlist so a late cancellation becomes a filled slot. Clients who no-show get a polite rebooking call that applies your policy consistently.</p>"),
],
"locksmith-answering-service": [
 ("Clear prices on the phone",
  "<p>Locksmith customers are wary of quotes that change on arrival, and the <a href=\"https://consumer.ftc.gov/articles/hiring-locksmith\" rel=\"noopener\" target=\"_blank\">FTC advises consumers</a> to ask for a price up front. Your receptionist quotes your service call, lockout, mileage and after-hours charges from your price list, explains what could change the final price, and texts the quote so the customer has it in writing. Transparent quoting wins the job and prevents disputes at the door.</p>"),
 ("Verification and licensing",
  "<p>Some US states license locksmiths, and most reputable companies verify ownership before opening a home or car. Your receptionist explains your verification policy during the call, such as photo ID matching the address or vehicle registration, so the customer has the documents ready. If a caller can't or won't verify, the call follows your rules, which may mean declining the job. Your license number can be quoted on request where your state requires one.</p>"),
 ("Commercial and property management accounts",
  "<p>Commercial work is steadier than lockouts: rekeys after staff changes, master key systems, access control and scheduled maintenance. Your receptionist manages these accounts separately, checks who is authorised to request work for each property, and books jobs around business hours. Property managers get one consistent contact who knows their buildings.</p>"),
 ("How fast a locksmith answering service needs to answer",
  "<p>A locked-out caller rarely waits. They search, tap the first number that looks local and move on if nobody answers. That makes answer speed the most important thing a locksmith answering service does. Your receptionist answers live, confirms the job type in the first few seconds, gives your price range and an honest arrival window, and dispatches before the caller has time to try someone else.</p>"
  "<p>Arrival windows come from your rules, not guesswork: which technician covers which zip codes, how long each zone usually takes to reach, and when to quote a longer window because of traffic, weather or a busy night. If no technician can reach the caller in a reasonable time, your receptionist says so rather than over-promising.</p>"),
 ("Automotive lockouts and key programming calls",
  "<p>Car calls need more detail than home lockouts. Your receptionist records the make, model and year, whether keys are lost or locked inside, the key type if the caller knows it (standard, transponder, remote head or push-to-start smart key), and the VIN where your process requires it for cutting or programming. They also explain what proof of ownership the technician will ask for, such as a registration or title matching the driver's ID, so the job isn't stalled on arrival.</p>"
  "<p>Child or pet locked in a vehicle is handled under your emergency rule: the caller is told to call 911 first, and your nearest technician is dispatched straight away.</p>"),
 ("Licensing, verified listings and trust on the first call",
  "<p>The locksmith trade has a reputation problem with call centers posing as local companies, which is why callers listen for a real business name and a clear price. According to ALOA, <a href=\"https://aloa.org/legislation/aloa-legislation.html\" rel=\"noopener\" target=\"_blank\">13 states required locksmith licensing as of January 2025</a>: Alabama, California, Connecticut, Illinois, Louisiana, Maryland, Nevada, New Jersey, North Carolina, Oklahoma, Oregon, Texas and Virginia. Google also requires locksmith businesses in the US and Canada to pass <a href=\"https://support.google.com/google-ads/answer/7167922\" rel=\"noopener\" target=\"_blank\">Advanced Verification</a> before advertising through Google Ads and Local Services.</p>"
  "<p>Your receptionist answers in your company name, gives your license number where your state requires one, and uses the same price list your technicians use. That consistency is what turns a cautious first-time caller into a booked job and, later, a repeat customer.</p>"),
],
"plumbing-answering-service": [
 ("After-hours plumbing calls: what goes out tonight and what waits",
  "<p>Night calls are where a plumbing company makes or loses money. Your receptionist sorts them with your rules, usually like this:</p>"
  '<div class="table-wrap"><table style="min-width:560px"><thead><tr><th scope="col">Goes out tonight</th><th scope="col">Booked for the morning</th></tr></thead><tbody>'
  '<tr><td>Active leak or burst pipe the caller cannot stop</td><td>Dripping tap or running toilet</td></tr>'
  '<tr><td>Sewage backing up into the home</td><td>Slow drain in one fixture</td></tr>'
  '<tr><td>No water to the whole property</td><td>Low pressure at one tap</td></tr>'
  '<tr><td>Water heater leaking onto the floor</td><td>Water heater replacement quote</td></tr>'
  "</tbody></table></div>"
  "<p class=\"mt-s\">For every call that goes out, the caller is first walked to the shutoff valve, hears your after-hours fee and gets a time window. Calls that wait are booked into the first open slot, so nobody has to call back.</p>"),
 ("What an answering service for plumbers needs to do, by company size",
  "<p>An answering service for plumbers is not one product. A one-truck owner-operator and a ten-truck shop lose calls for different reasons, so they need different things from the person on the phone.</p>"
  '<div class="table-wrap"><table style="min-width:560px"><thead><tr><th scope="col">Plumbing company</th><th scope="col">Where calls get lost</th><th scope="col">What the receptionist does</th></tr></thead><tbody>'
  '<tr><th scope="row">Owner-operator, 1 truck</th><td>Under a sink or in a crawlspace when the phone rings</td><td>Answers live, books into open slots, texts you only for emergencies and big jobs</td></tr>'
  '<tr><th scope="row">Small shop, 2 to 5 trucks</th><td>Office line busy, nobody covering lunch, evenings and Saturdays</td><td>Front desk plus overflow and after hours, confirmations and estimate follow-up</td></tr>'
  '<tr><th scope="row">Growing shop, 6+ trucks</th><td>Board changes all day, customers chasing arrival times</td><td>Booking plus dispatch updates, rescheduling and on-call paging at night</td></tr>'
  '</tbody></table></div>'
  "<p class=\"mt-s\">Whichever you are, the receptionist should work inside your field-service software and quote only the prices you give them. If you are comparing providers, start with our <a href=\"/guides/answering-service-cost/\">answering service cost guide</a>.</p>"),
 ("Price questions: diagnostic fees, trip charges and flat rates",
  "<p>\"How much to unclog a drain?\" is the most common question a plumbing company gets, and the answer decides whether the caller books. Your receptionist never invents a number. They quote exactly what is on your price sheet, which usually means one of three models:</p>"
  "<ul><li><strong>Service call or trip charge:</strong> a fixed fee to come out and diagnose, often credited against the repair.</li>"
  "<li><strong>Flat-rate pricing:</strong> set prices for common jobs such as a toilet rebuild or a main-line clear, quoted once the tech confirms the job on site.</li>"
  "<li><strong>Estimate visits:</strong> free or paid visits for bigger work like repipes, sewer lines and water heater replacements.</li></ul>"
  "<p>Callers also hear your after-hours and weekend rates before a plumber is sent, so there is no argument at the door.</p>"),
 ("Water heater, sewer and repipe leads",
  "<p>The biggest tickets in residential plumbing start as phone calls that sound routine. Your receptionist collects what your plumber or estimator needs to arrive prepared:</p>"
  "<ul><li><strong>Water heaters:</strong> tank or tankless, gas or electric, rough age and size if the caller can read the label, where it is installed, and whether it is leaking now. The <a href=\"https://www.energy.gov/energysaver/selecting-new-water-heater\" rel=\"noopener\" target=\"_blank\">Department of Energy's water heater guide</a> is a good reference for the replacement conversation.</li>"
  "<li><strong>Sewer and main lines:</strong> how many fixtures are backing up, whether there are big trees in the yard, the age of the home, and whether the customer wants a camera inspection.</li>"
  "<li><strong>Repipes and remodels:</strong> pipe material if known, number of bathrooms, whether the home is occupied, and the customer's timeline.</li></ul>"
  "<p>Every one of these is logged as a lead with its source, so you can see which marketing brings the high-value jobs.</p>"),
 ("Commercial and property management plumbing calls",
  "<p>Restaurants, offices and rental properties call differently from homeowners. Your receptionist checks who is authorised to order work for each property, records the work-order or PO number and any not-to-exceed amount, and books around business hours or tenant access. A restaurant with a backed-up floor drain before dinner service gets the priority your rules give it, and the property manager gets an update when the job is booked and when it is done.</p>"),
 ("Plumbing answering service or plumbing dispatcher?",
  "<p>A plumbing answering service answers calls and books jobs. A plumbing dispatcher also runs the board: who goes to which job, which truck has the drain machine or the camera, and when the customer hears the plumber is on the way. Many plumbing companies start with answering and add <a href=\"/services/dispatch/\">outsourced dispatch</a> once they have three or more plumbers on the road. With Top Dispatch both can be the same dedicated person.</p>"),
],
"hvac-answering-service": [
 ("After-hours HVAC answering service",
  "<p>An after-hours HVAC answering service picks up when the office is closed and decides, by your rules, which calls go to the on-call technician tonight. Most HVAC companies send out no-heat calls below a set indoor temperature, no-cool calls with an elderly or unwell occupant during a heat wave, and water leaking from an indoor unit. Gas smells follow a safety script first: leave the home and call the gas utility or 911.</p>"
  "<p>Everything else, from tune-ups to replacement quotes, is booked into the next open slot with a confirmation text. You get one summary in the morning, and your on-call tech is woken only for calls that need them. See how nights run on our <a href=\"/services/after-hours-answering/\">after-hours answering</a> page.</p>"),
 ("HVAC answering service or HVAC dispatcher?",
  "<p>An HVAC answering service answers and books calls. An HVAC dispatcher also assigns jobs to technicians, matches skills to equipment (heat pumps, boilers, commercial rooftop units) and reshuffles the day when a job runs long. Growing HVAC companies often add <a href=\"/services/dispatch/\">outsourced dispatch</a> once the owner spends part of every day rearranging the schedule.</p>"),
 ("Maintenance agreements: booking and renewals",
  "<p>Maintenance agreements smooth out HVAC revenue between heat waves and cold snaps. Your receptionist books members' spring cooling and fall heating tune-ups, offers the agreement on every repair call using your approved wording, and calls members whose agreement is about to lapse. Members are flagged in your software so they get the priority service your agreement promises.</p>"),
 ("Peak-season surge plan",
  "<p>When the first hot week arrives, an HVAC company's call volume can jump overnight. Before peak season we agree a plan with you: which calls jump the queue, which can wait for the next open slot, which callers get a callback window, and when to pause tune-up bookings. That way every caller hears a clear answer, even on the busiest day of the year.</p>"),
],
}
