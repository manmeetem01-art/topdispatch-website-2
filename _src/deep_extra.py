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
  '<p>See what this costs on our <a href="/pricing/">virtual receptionist pricing</a> page.</p>'),
],
"dispatch": [
 ("HVAC dispatcher vs. plumbing dispatcher: what changes",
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
