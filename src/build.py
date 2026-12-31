"""Builds Dan Collins' portfolio site as static HTML into ./dist.
Content comes only from master_cv.md, context_bank.md and Dan's cover letters.
Run: python3 build.py [outdir]
"""
import os, sys, shutil, html

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "dist")
SRC = os.path.dirname(os.path.abspath(__file__))

CONTACT = {
    "linkedin": "https://www.linkedin.com/in/danjamescollins",
    "email": "dancollinsJr@gmail.com",
}

THEMES = {
    "nhs": dict(brand="#005EB8", dark="#003087", tint="#E8F1FA", font="Arial, Helvetica, sans-serif", weight="700", label="NHS England"),
    "natwest": dict(brand="#5A287D", dark="#3C1053", tint="#F3ECF7", font="Inter, system-ui, sans-serif", weight="600", label="NatWest"),
    "vw": dict(brand="#001E50", dark="#001E50", tint="#E9EEF6", font="Inter, system-ui, sans-serif", weight="400", label="Volkswagen UK"),
    "frog": dict(brand="#111111", dark="#111111", tint="#F1F1F1", font="Inter, system-ui, sans-serif", weight="600", label="Frog"),
}

STATS = "https://digital.nhs.uk/data-and-information/publications/statistical/nhs-app-statistics/november-2026"

DISCLAIMER = ("Organisation colours are used to show where the work happened. This is a personal portfolio "
              "and isn't affiliated with or endorsed by any of these organisations.")

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">')


def bars(rows, caption):
    out = []
    for label, value, width, base in rows:
        cls = ' class="base"' if base else ''
        out.append(f'<div><div class="lab"><span>{label}</span><b>{value}</b></div>'
                   f'<div class="bar" aria-hidden="true"><i{cls} style="width:{width}%"></i></div></div>')
    return f'<figure class="fig"><div class="bars">{"".join(out)}</div><figcaption>{caption}</figcaption></figure>'


def steps(items, caption):
    lis = "".join(f'<li{" class=stop" if stop else ""}><b>{h}</b>{t}</li>' for h, t, stop in items)
    return f'<figure class="fig"><ol class="steps">{lis}</ol><figcaption>{caption}</figcaption></figure>'


def cats(items, caption):
    cells = "".join(f'<li class="{"on" if flag else ""}"><span aria-hidden="true">{"!" if flag else ""}</span>{name}</li>' for name, flag in items)
    return f'<figure class="fig"><ul class="cats">{cells}</ul><figcaption>{caption}</figcaption></figure>'


def capacity(before, after, caption):
    row = lambda n, cls: "".join(f'<i class="{cls}"></i>' for _ in range(n))
    return (f'<figure class="fig"><div class="cap"><div><p class="lab">Before</p><div class="sq" role="img" aria-label="{before} projects a quarter">{row(before, "base")}</div><p class="big">{before}</p></div>'
            f'<div><p class="lab">After</p><div class="sq" role="img" aria-label="{after} projects a quarter">{row(after, "")}</div><p class="big">{after}</p></div></div>'
            f'<figcaption>{caption}</figcaption></figure>')


def flow(a_big, a_txt, b_big, b_txt, caption, arrow="→"):
    return (f'<figure class="fig"><div class="flow"><div class="box"><b>{a_big}</b>{a_txt}</div><div class="arrow" aria-hidden="true">{arrow}</div>'
            f'<div class="box on"><b>{b_big}</b>{b_txt}</div></div><figcaption>{caption}</figcaption></figure>')


def facts(items, caption):
    cells = "".join(f"<li><b>{n}</b>{t}</li>" for n, t in items)
    return f'<figure class="fig"><ul class="facts">{cells}</ul><figcaption>{caption}</figcaption></figure>'


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def scorecard(o):
    rows = [("Target outcome", o["target"]), ("How we measured it", o["measure"]), ("Result", f'<b>{o["result"]}</b>'), ("Worth knowing", o["note"])]
    return ('<section class="score" aria-label="Outcome summary"><h2>The outcome in brief</h2><dl>'
            + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl></section>")


def sources(items):
    lis = "".join(f'<li><a href="{u}">{t}</a><span>{d}</span></li>' for t, u, d in items)
    return ('<section class="public"><h2>On the public record</h2><p>Independent sources that show the launch or its context. '
            'Whole-service figures are the work of many teams, not just mine.</p>'
            f'<ul class="srcs">{lis}</ul></section>')


def quote(t):
    return f'<p class="quote">{t}</p>'


CASES = [
    dict(
        slug="nhs-app-navigation-redesign", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager · 2023 to 2026",
        title="Redesigning the NHS App's navigation, then improving it again",
        lede="The NHS App had added lots of new services, and people were struggling to find them. We redesigned the navigation in 2023, against a ministerial deadline. Then we kept measuring, went back to users, and redesigned the structure itself in 2026.",
        card_num="+12.4%", card_lab="satisfaction", card_sum="Two redesigns, three years apart: launch, measure, learn, improve.",
        kpis=[("+12.4%", "satisfaction after the 2023 redesign"), ("−32%", "abandonment across six GP journeys, 2023"), ("29% → 74%", "success finding appointment notes in testing, 2026")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App, 39.8m registered users"), ("My role", "Senior Product Manager, leading the product team"),
                ("Worked with", "Delivery, design and technology leads, our release manager, and the Product & Platforms leadership team"),
                ("Methods", "Card sorting, tree testing, usability and accessibility testing, analytics, MVP scenario planning, phased app store roll-out")],
        ledger='Abandonment down 32%, satisfaction up 12.4%',
        outcome=dict(target='Take effort out of finding services, so more people complete their journeys.',
                     measure='Satisfaction, and abandonment across six GP journeys, before and after the 2023 launch. For 2026, user testing of the old and new navigation.',
                     result='Satisfaction up 12.4% and abandonment down 32% after the 2023 redesign. In 2026 testing, success finding appointment notes rose from 29% to 74%.',
                     note='The 2023 results are a before-and-after comparison, not a controlled test. The 2026 tests were small, and one task got harder.',
                     kind='Before and after', short='More people finish the GP journeys they start'),
        sources=[('NHS App release notes, December 2023', 'https://www.nhs.uk/nhs-services/online-services/nhs-app/nhs-app-help-and-support/nhs-app-release-notes/', 'The web redesign is listed on 12 December and the app redesign on 15 December 2023.'), ('NHS App Ambassadors newsletter, January 2024', 'https://content.govdelivery.com/accounts/UKNHSDIG/bulletins/3864e58', 'Confirms the new design had reached all users.'), ('NHS App release notes, March to June 2026', 'https://www.nhs.uk/nhs-app/nhs-app-help-and-support/nhs-app-technical-information/nhs-app-release-notes/', 'The new home screen, Profile and menu bar on 19 March 2026, then improvements to appointment notes in April and June.'), ('NHS App statistics, November 2026', 'https://digital.nhs.uk/data-and-information/publications/statistical/nhs-app-statistics/november-2026', 'The scale the navigation serves today: 95.3 million logins in a month, 53% more than a year earlier.')],
        sections=[
            ("2023: the problem", "<p>Since the last redesign, lots of new services had been added to the app. Research and analytics showed people were finding it harder to locate what they needed, especially anything outside the core services. Our target outcome was to take effort out of finding those services, so more people completed their journeys.</p>"
                              "<p>We were changing the global navigation, so almost every page was affected. There was a ministerial commitment to deliver by October 2023, but our forecast for the MVP that offered most value to users was late November or early December.</p>"),
            ("2023: what I did", ul("With our delivery, design and technology leads, I worked up three other MVP options and assessed each one on impact, risk, feasibility and timeframe.",
                              "I gave every timeframe a delivery confidence percentage, based on how many unknowns were left in the development work.",
                              "I described each option's limits from a user's point of view, using our research.",
                              "I protected time for regression testing and a phased roll-out through the app stores, so we could watch stability and feedback as we scaled up through winter, a busy time for the NHS.",
                              "With our release manager, I set out what leadership could trade to go faster, and the risk of each: less automated regression testing, which meant more bugs and tech debt, or a big-bang release we couldn't learn from.",
                              "I talked the recommendation through with key members of the leadership team one by one, before it went to the whole group.")),
            ("2023: what happened", steps([("Plan", "Ministerial commitment: October 2023", False),
                                     ("October", "Released to NHS staff, including our leadership team, for internal testing", False),
                                     ("Dec to Jan", "Staggered public roll-out through the app stores", False),
                                     ("Result", "Satisfaction up 12.4%, drop-off down 32%", False)],
                                    "Leadership agreed to take the November date to the minister. The October staff release showed real progress and bought us time to test properly.")
                              + bars([("Abandonment before the redesign", "baseline", 100, True), ("Abandonment after", "32% lower", 68, False)],
                                     "Drop-off across six GP journeys after the redesign.")),
            ("After launch: what we learned", "<p>We tracked surveys, app store reviews and social media from the first release to full roll-out. More people found the app easy to use than difficult, but the feedback also showed us what we hadn't solved.</p>"
                + ul("<b>Checking a prescription had become harder.</b> Requesting a repeat prescription and checking its status sat in separate places, and people expected them together.",
                     "<b>Change is hard, even when it helps.</b> People who knew the old layout wanted warning before it moved, especially those who find unplanned change difficult.",
                     "<b>The menu bar didn't fit every phone.</b> On smaller phones, usually with larger text turned on, the Messages button was cut off.")),
            ("2026: going back to the structure", "<p>In 2026 we looked again at how the whole app was organised, not just its menus.</p>"
                + facts([("12", "rounds of mixed-methods research"), ("60+", "services sorted by users into groups that made sense to them"), ("12", "core journeys tested, old navigation against new")],
                        "The research programme I helped design with our lead researcher.")
                + "<p>The clearest insight was that people see the app as a way to get care, not as a set of categories. Familiar tasks like prescriptions and appointments worked much better than broad labels.</p>"
                + "<p>I set objectives, wrote recruitment criteria, ran sessions with patients and clinicians, and owned the analysis for several rounds. We worked with RNIB, RNID and NRAS, and tested with people who use assistive technology.</p>"),
            ("2026: what changed", steps([("Home", "A new home screen that leads with health tasks", False),
                                          ("Three areas", "Home, Messages and Profile, in one menu bar", False),
                                          ("Health record", "Split into sections people can go straight to", False),
                                          ("After launch", "Appointment notes made easier to find, then easier to read", False)],
                                         "The new structure launched in March 2026, with improvements in April and June.")
                + '<p>Splitting up the health record was a project of its own. <a href="nhs-app-health-record.html">Read how we did it safely</a>.</p>'),
            ("2026: what improved, and what didn't", bars([("Finding appointment notes: old navigation", "29%", 29, True), ("New navigation", "74%", 74, False)],
                                                          "Success rate in user testing.")
                + bars([("First click right for test results: old navigation", "15 of 30", 50, True), ("New navigation", "29 of 30", 29 / 30 * 100, False)],
                       "Unmoderated testing with 30 people.")
                + bars([("Finding a hospital referral appointment: old navigation", "28 of 30", 28 / 30 * 100, True), ("New navigation", "13 of 30", 13 / 30 * 100, False)],
                       "The same 30-person test. This task got harder.")
                + "<p>Appointment notes and test results became much easier to find. But fewer than half could find a hospital referral appointment, so the new structure didn't work for everything.</p>"),
            ("What it shows", quote("A deadline is a constraint, not a reason to ship the wrong thing. Giving leaders real options, with honest confidence levels, made the user-centred plan the easy one to back. And launch is where the learning starts, so plan for the version after it.")),
        ]),
    dict(
        slug="nhs-app-health-record", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager",
        title="Splitting up the GP health record, safely and without slowing it down",
        lede="As part of the redesign, we split the GP health record into seven separate sections. That raised two hard problems: a clinical safety rule that could have added a warning screen to every section, and a legacy GP system that sent all the data in one slow call.",
        card_num="4 of 7", card_lab="sections need a warning, not all 7", card_sum="Clinical safety, information governance and a legacy API, balanced against a better experience.",
        kpis=[("4 of 7", "sections show a warning screen, not all 7"), ("2–3s", "legacy load moved into login, where users didn't notice it"), ("7", "sections people can go straight to")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App GP health record"), ("My role", "Senior Product Manager"),
                ("Worked with", "Clinical safety, information governance, technical architecture, performance analysts, data engineers, user research, design, content design and the GP IT supplier"),
                ("Methods", "Cross-functional workshops, incident data, rapid prototyping, technical spike, performance testing, Splunk dashboards")],
        ledger='4 warnings instead of 7, with sections ready to open',
        outcome=dict(target='Make each part of the record easier to find, without weakening clinical safety or slowing it down.',
                     measure='Incident data and user testing for the warnings. Before-and-after load times in Splunk for speed.',
                     result='Warnings on 4 sections instead of 7, and the 2 to 3 second wait gone from inside the record.',
                     note="The slow call still happens. We moved it to login, where people expect a pause, and tested that they didn't notice.",
                     kind='Before and after', short='People reach sensitive records safely, without the wait'),
        sections=[
            ("The situation", "<p>The GP health record grouped seven kinds of information in one place. Research told us that giving each one its own section in the new navigation would make them much easier to find.</p>"),
            ("Problem one: a warning on every section", "<p>Late in planning, our clinical safety team asked whether each new section needed its own warning screen. Those screens matter. They protect people from seeing distressing news, like a worrying test result, before they've spoken to a clinician, and they help protect people in coercive relationships. But our data showed people often looked at several sections in one visit, so they'd have had to click through warning after warning.</p>"
                + ul("I ran cross-functional workshops with clinical safety, information governance, engineering and design to agree what was non-negotiable.",
                     "With user researchers, I reviewed incident data from our service desk to find which information people found most sensitive.",
                     "We turned that into hypotheses we could test, such as “repeated warnings lose their impact and can erode trust”.",
                     "I supported design and content design to prototype and test the consent flows, and embedded an information governance lead in the team so decisions didn't wait for meetings.")
                + cats([("Test results", True), ("Consultations and events", True), ("Health conditions", True), ("Medicines", True),
                        ("Documents", False), ("Allergies", False), ("Immunisations", False)],
                       "The seven health record sections. The four marked show a warning screen; the other three don't.")),
            ("Problem two: a legacy system", "<p>The GP IT systems sent all seven categories in one API call when someone opened their record, which took 2 to 3 seconds. The supplier couldn't split the API in the short term, and repeating that call for every new section would have made each one slow.</p>"
                + ul("I led a technical spike with our architects, a performance analyst, design and the GP IT supplier to test a new idea: make the call during login and cache the result.",
                     "Login already took about 2 seconds. With user researchers we tested whether people would notice a little more. They expect a pause at login, but are much less patient once they're inside a feature.",
                     "Content designers tested loading patterns to manage the wait.",
                     "I set up before-and-after measures, with Splunk dashboards built by performance analysts and data engineers, and negotiated a high-fidelity test environment from the supplier.")
                + flow("2–3s", "wait when opening the record", "Instant", "sections open with data already loaded at login", "Moving one legacy call earlier in the journey.")),
            ("What happened", "<p>We agreed to show the warning only on the four most sensitive sections, which cut out repeated warnings while keeping people aware of the risks. Users didn't notice any extra delay at login, and the health record sections loaded much faster because the data was already there. We did it within our original timeframe.</p>"
                              "<p>Our findings also helped make the case for fixing the root cause. The supplier committed to splitting its API into smaller endpoints, but that work didn't happen in 2026 as planned. Our fix didn't depend on it.</p>"),
            ("What it shows", quote("Clinical safety and a good experience weren't really in conflict. Once we understood why the warning existed, we could put it where it did its job.")),
        ]),
    dict(
        slug="nhs-app-patient-messaging", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager",
        title="Free GP messages through the NHS App, with Accurx",
        lede="GP practices were paying to text their patients. I led the integration that lets practices using Accurx send those messages through the NHS App instead, for free.",
        card_num="£1m+", card_lab="saved a year", card_sum="A supplier integration taken from requirements and clinical safety sign-off to a phased rollout.",
        kpis=[("1.5m", "patients reached"), ("£80k", "a month saved on appointment reminders alone"), ("£1m+", "annual operational savings")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App messaging"), ("Partner", "Accurx"),
                ("My role", "Owned the vendor partnership end to end"), ("Worked with", "Accurx, clinical safety, technical and operational teams, GP practices")],
        ledger='£1m+ saved a year, 1.5m patients reached',
        outcome=dict(target='Cut what the NHS pays to text patients, and give people one place for messages from their GP.',
                     measure='Patients and practices reached in the phased rollout, and text message costs avoided.',
                     result='1.5 million patients reached across 107 practices. More than £1m a year saved.',
                     note='Appointment reminders alone save about £80k a month, or £960k over a year, so most of the saving comes from one message type.',
                     kind='Costs avoided', short='The NHS spends less on texting patients'),
        sources=[('Digital Health, October 2023', 'https://digitalhealth.net/2023/10/accurx-integrates-batch-messaging-to-patients-to-nhs-app', 'Coverage of Accurx batch messaging going live in the NHS App after a three-month trial.'), ('NHS England, May 2024', 'https://www.england.nhs.uk/2024/05/nhs-app-messaging-saved-nhs-more-than-1-million-in-last-year/', "NHS England's own estimate for all NHS App messaging in 2023/24: at least £1.1m saved on 22.5 million messages."), ('NHS App statistics, November 2026', 'https://digital.nhs.uk/data-and-information/publications/statistical/nhs-app-statistics/november-2026', 'The channel today: 54.3 million messages delivered in a month, 52% more than a year earlier.')],
        sections=[
            ("The situation", "<p>NHS England was paying high SMS costs for messages from GP practices to patients, sent through Accurx. Messages in the NHS App are free, and they give patients more choice about how they hear from their practice.</p>"),
            ("What I did", steps([("Requirements", "Agreed what the integration had to do for patients and practices", False),
                                  ("Guidance", "Guided Accurx on content rules and the NHS App messaging API", False),
                                  ("Clinical safety", "Took it through clinical safety sign-off", False),
                                  ("Phased rollout", "Worked with technical and operational teams to make it simple for GP surgeries", False)],
                                 "From requirements to rollout.")),
            ("What happened", '<figure class="fig"><div class="dots" role="img" aria-label="107 dots, one for each GP practice in the phased rollout">' + "<i></i>" * 107 + '</div>'
                              '<figcaption>Each dot is one of the 107 GP practices in the phased rollout, which reached 1.5 million patients.</figcaption></figure>'
                              + facts([("£80k", "saved a month on appointment reminders"), ("£960k", "the same saving over a year"), ("£1m+", "total annual operational savings")],
                                      "Where the saving comes from. The yearly reminder figure is the monthly one multiplied by 12.")
                              + "<p>GPs using Accurx can now send messages straight to the NHS App for free, and every Accurx practice in England is covered. Appointment reminders alone save about £80k a month, and operational savings are more than £1m a year.</p>"),
            ("What it shows", quote("Owning a supplier partnership in a regulated service means owning the safety case and the rollout, not just the requirements.")),
        ]),
    dict(
        slug="nhs-app-native", theme="nhs",
        meta="NHS England · NHS App · Product lead",
        title="Moving the NHS App's most-used journeys to native iOS and Android",
        lede="I'm product lead for moving the six most-used logged-in journeys, about 120 screens, from older Vue.js web views to native screens, coordinated across 7 feature teams I don't manage.",
        card_num="~120", card_lab="screens going native", card_sum="Re-platforming across 7 feature teams, plus the design system 8 teams build with.",
        kpis=[("~120", "screens moving to native"), ("7", "feature teams coordinated"), ("8", "product teams on the design system")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App logged-in journeys and design system"), ("My role", "Product lead for re-platforming; owner of the design system"),
                ("Worked with", "7 feature teams, engineering, design, data, clinical safety, suppliers"), ("Tools", "Native iOS and Android, VS Code, GitHub, Microsoft Copilot")],
        ledger='Fewer bespoke components across 8 teams',
        outcome=dict(target='Make the busiest journeys more usable and accessible, on foundations other teams can build on.',
                     measure='For the design system, the number of pull requests for bespoke components. Native journeys will be compared with the web versions they replace.',
                     result='Bespoke component requests fell in both major programmes. The native move is still in progress.',
                     note='User outcomes for native will follow once the journeys are live.',
                     kind='In progress', short='Teams build on shared parts, not one-offs'),
        sections=[
            ("The situation", "<p>The NHS App's busiest logged-in journeys were built as Vue.js web views inside the app. Native screens are more usable and more accessible, so we're moving them across.</p>"),
            ("What I'm doing", flow("6", "journeys in older Vue.js web views", "~120", "native iOS and Android screens", "Rolled out across 7 feature teams.")
                               + ul("Coordinating the roll-out across 7 feature teams.",
                                    "Making the call to fix the foundations first. I deferred eye-catching features, like offline access to messages and records, so we could put a new state management model in place that every team can build on.",
                                    "Watching real use in an accessibility lab. We filmed over people's shoulders so they could use our prototype on their own iPhone as they normally would.",
                                    "Building accessibility in: dynamic text sizing, high-contrast and dark mode, and the platforms' accessibility APIs.")),
            ("The design system underneath", "<p>I own the NHS App design system: its components, design tokens, documentation, guidance and onboarding for 8 product teams. Through two major programmes, pull requests for bespoke components fell as teams moved onto shared components.</p>"),
            ("Bringing AI into how we work", "<p>I introduced AI-assisted workflows to the team: VS Code and GitHub-based prompt automation with skill.md files, and Microsoft Copilot in agent mode. They've greatly sped up how we get from discovery to backlog.</p>"),
        ]),
    dict(
        slug="nhs-app-ab-test", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager",
        title="A/B testing clearer signposts to online consultations",
        lede="People were getting lost when the NHS App handed them over to online consultation services run by other providers. We tested a simple fix: tell them who the provider is.",
        card_num="24.02%", card_lab="conversion, up from 22.59%", card_sum="A small change to navigation, tested properly with hundreds of thousands of users.",
        kpis=[("22.59%", "conversion without the change"), ("24.02%", "conversion with it"), ("+6.3%", "relative uplift, tested with about 364,000 people")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App links to online consultation services"), ("My role", "Senior Product Manager"),
                ("Methods", "Hypothesis-led A/B testing")],
        ledger='Conversion up from 22.59% to 24.02%',
        outcome=dict(target='Fewer people giving up when the app hands them to another provider.',
                     measure='A/B test with 10% of PATCHS users, about 364,000 people.',
                     result='Conversion rose from 22.59% to 24.02%.',
                     note='That is a 6.3% relative improvement, or about 1,430 more people getting through for every 100,000 in the test.',
                     kind='Controlled test', short='More people reach an online consultation'),
        sections=[
            ("The situation", "<p>The NHS App links to online consultation services from other providers. People weren't sure who the provider was, or why the design changed after they tapped the link. Some gave up.</p>"),
            ("What we did", quote("Hypothesis: adding the online consultation provider's name to the navigation will increase confidence and reduce abandonment.")
                            + ul("We added the provider's name, for example PATCHS, to the navigation in the app.",
                                 "We ran an A/B test with 10% of PATCHS users, about 364,000 people, to get a statistically significant result.")),
            ("What happened", bars([("Control", "22.59%", 22.59 / 25 * 100, True), ("With the provider's name", "24.02%", 24.02 / 25 * 100, False)],
                                   "Conversion in each group: a 1.4 percentage point uplift.")
                              + "<p>The test backed our hypothesis. Clear information about the provider gave people the confidence to carry on.</p>"),
            ("What it shows", quote("Small, cheap changes are worth testing properly. At NHS App scale, a 1.4 point uplift is a lot of people getting the care they came for.")),
        ]),
    dict(
        slug="natwest-covid-loans", theme="natwest",
        meta="NatWest · Business Banking · Product Manager · 2020",
        title="COVID-19 business loans, live within days",
        lede="When the government announced emergency loans for businesses, I digitised NatWest's COVID-19 business loan journeys under acute time pressure, and looked after my team while we did it.",
        card_num="+16%", card_lab="loan applications", card_sum="Application and fraud-check journeys shipped days after government announcements.",
        kpis=[("+16%", "loan applications vs. the old journey"), ("Days", "from announcement to live"), ("3", "PMs I line-managed")],
        glance=[("Organisation", "NatWest, Business Banking"), ("My role", "Product Manager with full product ownership"),
                ("Worked with", "Product, Legal, Risk, Compliance, Credit and Front Office Transformation"), ("Also", "Line-managed three PMs")],
        ledger='Applications up 16%',
        outcome=dict(target='Get emergency funding to businesses quickly, and take pressure off the phone lines.',
                     measure='Loan applications from May 2020 to March 2021, against the baseline before the journey went digital.',
                     result='Applications up 16%, with journeys live within days of each announcement.',
                     note="Demand was unusual in that period, so this isn't a controlled comparison.",
                     kind='Before and after', short='More businesses can apply for emergency funding'),
        sections=[
            ("The situation", "<p>Businesses needed emergency funding quickly, and a huge number of customers applied for government-backed loans, more than the phone lines could absorb. NatWest needed digital loan journeys live within days of each government announcement, with fraud checks built in.</p>"),
            ("What I did", ul("Shipped the application and fraud-check journeys within days of each government announcement.",
                              "Kept Legal, Risk, Compliance and Credit informed, with risks and mitigations out in the open, so we could move fast and stay compliant.")),
            ("What happened", bars([("Applications before digitisation", "baseline", 86, True), ("Applications after", "+16%", 100, False)],
                                   "Loan applications from May 2020 to March 2021, against the pre-digitisation baseline.")),
            ("Looking after the team", "<p>The pace was intense for months. New teams were formed, the targets were aggressive, and everyone was suddenly working from home. I line-managed three PMs through it, two junior and one mid-weight.</p>"
                + ul("Nothing clever: a weekly one-to-one we called TFI Friday, to talk about anything, work or not, including highlights and challenges.",
                     "I tried to model good habits: blocking out focus time and breaks in my calendar, not messaging out of hours, and checking each person's workload with their project lead every sprint.",
                     "I moved one of my team to reduced hours so he could manage childcare.",
                     "I gave recognition the way each person preferred, whether that was in an all-hands or one to one.")
                + "<p>My team stayed in their roles long after I left the bank, and our Digital Innovation team stayed in the top quartile for staff satisfaction throughout COVID.</p>"),
            ("What it shows", quote("Regulation and speed can go together. So can a hard deadline and a team that's looked after.")),
        ]),
    dict(
        slug="natwest-connect", theme="natwest",
        meta="NatWest · Business Banking · Product Manager",
        title="Testing a new vision for business banking before the bank built it",
        lede="NatWest wanted to offer small businesses more than payments, before fintechs like Tide and Monzo won them over. I helped shape that vision, called Connect, got the business division behind it, and tested whether customers would really change how they work.",
        card_num="6 weeks", card_lab="of real use, before any big build", card_sum="20 interviews, a working prototype and a diary study showed what a dashboard would have to beat.",
        kpis=[("20", "business owners interviewed"), ("3 sprints", "to a working cash flow insights prototype"), ("6 weeks", "diary study with live Open Banking data")],
        glance=[("Organisation", "NatWest, Business Banking"), ("Product", "NatWest Connect"), ("My role", "Product Manager"),
                ("Partner", "Personetics (open banking insights)"), ("Methods", "Jobs-to-be-done interviews, diary study, personas and journey maps, technical spike, load testing")],
        ledger='Weak case found in 6 weeks, before a big build',
        outcome=dict(target='Find out whether a single dashboard would help small businesses enough to change how they manage money.',
                     measure='Interviews with 20 business owners, then a six-week diary study using a prototype with live Open Banking data.',
                     result="It wasn't enough to replace their spreadsheets and accounting software, and we knew before any significant build.",
                     note='The diary study tested what owners did over time, not just what they told us in interviews.',
                     kind='Diary study', short="The bank avoids building something people won't switch to"),
        sections=[
            ("The situation", "<p>The idea behind Connect was one dashboard that brought NatWest's new digital services, like invoicing and payroll, together with better ways to see cash flow. It needed other proposition teams to work with us, so we were really pitching to the rest of the bank.</p>"),
            ("Starting with users", "<p>I led generative research with 20 business owners and leaders, from sole traders to scale-ups, often in their own workplaces, to understand their jobs to be done. We built personas and journey maps, and those insights shaped the Connect roadmap.</p>"),
            ("Getting the bank on board", ul("I commissioned one of the bank's agencies to make a vision film for the quarterly town hall. It showed how Connect would give other teams' services more exposure and help stop customers leaving.",
                                             "I recruited an advocate from each proposition team. They came to our sprint demos and backlog refinement, so communication went both ways.")),
            ("Proving it could work", "<p>We integrated cash flow insights from Personetics, an open banking supplier, into the prototype. With design and research we chose the insights small businesses found most useful, like supplier overspend alerts: “You've spent 45% more with Supplier X this month.”</p>"
                + ul("I ran a technical spike with the supplier before we committed, and got their documentation to the team even earlier.",
                     "I brought in our lead technical architect and planned load testing in Postman for a possible private beta with 20,000+ daily visitors.",
                     "I embedded an information governance colleague in the squad, so working with real customer data stayed FCA-compliant without slowing us down.",
                     "I embedded the supplier's developer in our team for a sprint, so we could style the insights to NatWest's standards in real time.")),
            ("What six weeks of real use showed", steps([("Interviews", "20 owners told us where managing money was hard", False),
                                                        ("Prototype", "Accounts, invoices and payments in one place", False),
                                                        ("Diary study", "Six weeks with live Open Banking data", False),
                                                        ("Finding", "Not enough to replace the tools people already had", True)],
                                                       "From what people said to what they did.")
                + "<p>I designed the diary study and owned the analysis. Owners already had spreadsheets for cash flow and accounting software wired into their other systems. A dashboard that only showed the same information in one place didn't give them enough reason to switch.</p>"),
            ("What happened", "<p>The film and the advocates built real excitement across the bank, and the advocates helped us plan the detailed collaboration we needed to test individual features. We had a working proof of concept within three sprints, built so we could add the rest of the insights easily later.</p><p>The diary study then challenged the idea itself, before the bank had paid for any significant build. The findings fed into Business Banking strategy.</p>"),
            ("What it shows", quote("Getting a bank excited about an idea is one job. Finding out whether customers will change their habits for it is another, and it is the one that saves the money.")),
        ]),
    dict(
        slug="natwest-supply-chain-health", theme="natwest",
        meta="NatWest · Business Banking · Product Manager · 2020",
        title="Unblocking a product by testing the risk, not arguing about it",
        lede="During COVID-19 my team built a tool to help small businesses check the financial health of their suppliers. Users liked it, but governance blocked it. I got it in front of real customers by turning their concern into a test, and then recommended stopping when the evidence came in.",
        card_num="53", card_lab="of 1,000 visitors finished, so we stopped", card_sum="A blocked product, a two-week live beta, and a clear decision not to spend more on it.",
        kpis=[("< 3 months", "from idea to alpha"), ("~1,000", "visitors in a two-week live beta"), ("5%", "completed it, so we stopped")],
        glance=[("Organisation", "NatWest, Business Banking"), ("My role", "Lead PM, Small Business R&D programme"),
                ("Worked with", "My team leads, the bank's governance community, help desk and social media teams"), ("Methods", "Prototyping, UserZoom testing, staged roll-out, sentiment thresholds")],
        ledger='Stopped after 2 weeks, at 5% completion',
        outcome=dict(target='Help small businesses judge the financial health of their suppliers during COVID-19.',
                     measure='A two-week public beta shown to 10% of NatWest Business website traffic, with a survey inside the tool.',
                     result='About 1,000 visitors, 53 completions (5%), and an average recommend score of 3 out of 6. I recommended stopping.',
                     note='Usability testing with 12 people had pointed the other way. The beta cost two weeks, and saved us scaling the wrong product.',
                     kind='Live beta', short="The bank stops investing in a product people don't use"),
        sections=[
            ("The situation", "<p>We were asked how NatWest could help small businesses with the economic impact of COVID-19. We built a Supply Chain Health Tool that showed key financial health measures for any limited company, using public Companies House data.</p>"
                              "<p>The concept tested well. But governance leads worried about reputational risk: what if the tool gave one of the bank's own customers a poor rating? Leadership blocked further testing, after encouraging the idea earlier on. The team had worked hard to reach alpha in under three months, so it was a real blow.</p>"),
            ("What I did", ul("I designed a staged roll-out to gather evidence on the exact risk governance had raised, watching the help desk, surveys and social media as more people saw the tool.",
                              "I set review points with clear thresholds: we'd only move on if at least 90% of feedback was neutral or positive.",
                              "I brought my team leads into a month of negotiation with governance, so they owned the plan and understood the concerns.")
                           + steps([("Alpha", "Prototype tested with 12 people on UserZoom", False),
                                    ("Agreement", "Governance backs a staged plan with clear thresholds", False),
                                    ("Live beta", "Two weeks, shown to 10% of NatWest Business website traffic", False),
                                    ("Stop", "Stopped when use fell short of what research predicted", True)],
                                   "The tool's path from blocked concept to a decision.")),
            ("What happened", "<p>Governance agreed to the plan, and the tool went from blocked to live. Then real use told a different story from our testing.</p>"
                              + bars([("Visited the tool", "about 1,000", 100, True), ("Completed it", "53 (5%)", 5.3, False)],
                                     "Two-week public beta on 10% of NatWest Business website traffic. The site had about 80,000 visitors a day.")
                              + "<p>In usability testing, most of our 12 participants said they'd use the data as a starting point for looking into a supplier. In the beta, the average recommend score was 3 on a scale of 0 to 6, and the comments explained why: owners check on a supplier by talking to them. I recommended we didn't take it further.</p>"
                              "<p>Across the wider Small Business R&D programme we validated, then de-prioritised, several concepts at alpha. What we learned fed directly into Business Banking strategy.</p>"),
            ("What it shows", quote("Governance concerns are hypotheses too, and you can test them. And what people say in a session isn't always what they do, so it's worth seeing both before investing more.")),
        ]),
    dict(
        slug="natwest-design-sprints", theme="natwest",
        meta="NatWest · Digital Innovation · Product Manager · 2020 to 2021",
        title="Doubling discovery capacity with design sprints",
        lede="NatWest's Digital Innovation programme could only run six discovery projects a quarter, each taking twelve weeks. I brought in design sprints to make discovery faster and more confident.",
        card_num="6 → 12", card_lab="discovery projects a quarter", card_sum="An RFP, a new six-week process, and teams that could test a prototype in five days.",
        kpis=[("6 → 12", "discovery projects a quarter"), ("12 → 6", "weeks per discovery"), ("5 days", "from hypothesis to a tested prototype")],
        glance=[("Organisation", "NatWest, Digital Innovation programme"), ("My role", "Product Manager"),
                ("Worked with", "Head of department, six discovery teams, an external innovation agency"), ("Methods", "Design sprints, RFP and vendor management, alpha and beta prototypes")],
        ledger='6 to 12 discovery projects a quarter',
        outcome=dict(target='Test more ideas each quarter, with more confidence in the result.',
                     measure='Discovery projects completed each quarter, and weeks per project, across six teams.',
                     result='From 6 to 12 projects a quarter, and from 12 weeks to 6.',
                     note='Speed only matters if decisions get better. The time saved went into more rounds of testing with users.',
                     kind='Before and after', short='Teams learn twice as fast'),
        sections=[
            ("The situation", "<p>The programme tested new ideas for the NatWest website and app with proposition owners across the bank. Six teams each ran one discovery a quarter, over twelve weeks. That led to a recommendation, but only after a lot of time and budget.</p>"
                              "<p>I wanted two things: more confidence in what came out of discovery, with more time to test and refine with users, and a shorter process so we could run more projects.</p>"),
            ("What I did", ul("I recommended to my head of department that we bring in external innovation leads who knew design sprints, to lead and then train our six discovery teams.",
                              "I ran a two-month RFP and hired an agency with a proven design sprint track record.",
                              "With their leads I defined a six-week process: hypotheses, alpha and beta prototypes, user testing and a limited release, then a clear decision to invest and scale, or retire the idea.")),
            ("What happened", capacity(6, 12, "Discovery projects a quarter across our six teams, 2020 to 2021.")
                              + "<p>Capacity doubled. Teams could go from a hypothesis to testing an interactive Figma prototype in five days, so they had time for more rounds with users. As they grew more confident, we relied less and less on the external leads.</p>"),
            ("What it shows", quote("Going faster didn't mean less evidence. It meant more rounds of testing with users.")),
        ]),
    dict(
        slug="volkswagen-configurator", theme="vw", earlier=True,
        meta="Volkswagen UK · Tribal Worldwide and in-house",
        title="The Volkswagen car configurator, from both sides of the table",
        lede="I worked on Volkswagen UK's digital platform twice: first at its agency, Tribal Worldwide, then in-house as Digital Product Owner, launching the car configurator on volkswagen.co.uk and iOS.",
        card_num="Web + iOS", card_lab="configurator launch", card_sum="An MVP shaped by research, delivered by teams in London and Wolfsburg.",
        kpis=[("2", "countries' delivery teams"), ("Web + iOS", "configurator launch"), ("Every", "UK franchised retailer on the iOS app")],
        glance=[("Organisation", "Volkswagen UK, Passenger Cars"), ("Roles", "Senior Account Manager and Account Director at Tribal Worldwide (2010 to 2013); Digital Product Owner (2017 to 2018)"),
                ("Worked with", "Agency teams, VW UK IT, compliance, product marketing, VW Group roll-out team in Wolfsburg"), ("Methods", "Evaluative research, MoSCoW prioritisation, backlog ownership")],
        ledger='Launched on web and iOS from two countries',
        outcome=dict(target='Launch one configurator that works for UK customers on web and iOS.',
                     measure='Launch of the agreed MVP on both platforms.',
                     result='Live on volkswagen.co.uk and iOS, delivered by teams in London and Wolfsburg.',
                     note='This is a delivery result rather than a sales one.',
                     kind='Delivered', short='Car buyers can configure on web and iOS'),
        sections=[
            ("Agency side, 2010 to 2013", "<p>At Tribal Worldwide I oversaw the account's move from a single desktop website to a responsive platform and a consumer iOS app, the Volkswagen UK Car Configurator. We also rolled out a national retailer iOS app to every franchised Volkswagen retailer in the UK, and kept improving the sales performance of volkswagen.co.uk with strategy, UX and design leads.</p>"),
            ("In-house, 2017 to 2018", flow("London", "UK delivery team", "Wolfsburg", "VW Group roll-out team", "One backlog, two countries.", "↔")
                                       + ul("Led product to launch the configurator on volkswagen.co.uk and iOS.",
                                            "Shaped the MVP with MoSCoW prioritisation, based on evaluative user research and technical feasibility.",
                                            "Owned the backlog across the agency team, local IT, compliance, product marketing and the Group team in Wolfsburg.")),
            ("What it shows", quote("I've been the agency and the client on the same product, so I know what each side needs from the other.")),
        ]),
    dict(
        slug="frog-stagecoach-aa", theme="frog", earlier=True,
        meta="Frog (formerly Rufus Leonard) · Digital Account Director",
        title="Website redesigns that sold more bus tickets and breakdown cover",
        lede="At Frog I led several brands through digital transformation, including the redesigns of stagecoachbus.com and theAA.com.",
        card_num="+50%", card_lab="AA Breakdown conversion", card_sum="Redesigns of stagecoachbus.com and theAA.com that grew conversion and revenue.",
        kpis=[("+23%", "Stagecoach conversion"), ("£630k", "extra Stagecoach ticket revenue"), ("+50%", "AA Breakdown conversion")],
        glance=[("Agency", "Frog (formerly Rufus Leonard)"), ("Clients", "Stagecoach, The AA, London Business School, Lloyds Bank"),
                ("My role", "Digital Account Director and project lead"), ("Recognition", "Sitecore 2015 Experience Awards: Best use of contextual intelligence")],
        ledger='Stagecoach revenue up £630k, AA conversion up 50%',
        outcome=dict(target='Turn two large website rebuilds into more online sales.',
                     measure='Conversion and revenue after each relaunch. Stagecoach was measured over the first six weeks.',
                     result='Stagecoach conversion up 23% and ticket revenue up £630k. AA Breakdown conversion up 50%.',
                     note='Six weeks is an early read, and I led these as agency project lead with large client and partner teams.',
                     kind='Before and after', short='More people buy bus tickets and breakdown cover online'),
        sources=[('Sitecore Experience Awards, May 2016', 'https://www.sitecore.com/en-gb/company/press-and-media/press-releases/2016/05/sitecore-announces-uk-winners-of-sitecore-experience-awards-2015', 'Stagecoach named UK winner for Best Use of Contextual Intelligence.'), ('Liverpool Business News, December 2015', 'https://lbndaily.co.uk/stagecoach-bus-passengers-to-benefit-from-transformational-new-website/', 'The Stagecoach launch, designed by Rufus Leonard, as part of a three-year, £11m digital programme.')],
        sections=[
            ("The situation", "<p>Both brands needed large website platform rebuilds. I led the projects, the internal teams and the relationship with board-level client sponsors.</p>"),
            ("Stagecoach UK Bus", bars([("Conversion rate", "+23%", 23 / 50 * 100, False), ("Ticket revenue (£630k)", "+30%", 30 / 50 * 100, False)],
                                       "In the six weeks after stagecoachbus.com relaunched in December 2015. The project won Best use of contextual intelligence at the Sitecore 2015 Experience Awards.")),
            ("The AA", bars([("Conversion rate", "+50%", 100, False), ("Revenue", "+23%", 46, False), ("Average transaction value", "+5%", 10, False)],
                            "Across Breakdown products after theAA.com relaunched in May 2016.")),
            ("What it shows", quote("Before I moved in-house, I spent years making sure big platform launches paid off for the business.")),
        ]),
]


def theme_style(key):
    t = THEMES[key]
    return (f'--brand:{t["brand"]};--brand-dark:{t["dark"]};--brand-tint:{t["tint"]};'
            f'--brand-font:{t["font"]};--brand-weight:{t["weight"]}')


def head(title, desc, depth):
    p = "../" * depth
    return (f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">'
            f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'{FONTS}<link rel="stylesheet" href="{p}site.css"></head><body>')


def header(depth):
    p = "../" * depth
    return (f'<header class="top"><div class="wrap"><a class="mark" href="{p}index.html"><b>DC</b><span>Dan Collins</span></a>'
            f'<nav class="nav" aria-label="Main"><a href="{p}index.html#work">Case studies</a><a href="{p}index.html#experience">Experience</a>'
            f'<a class="cta" href="{p}index.html#contact">Get in touch</a></nav></div></header><main>')


def footer():
    return (f'</main><footer class="foot"><div class="wrap"><p class="small">{DISCLAIMER}</p>'
            f'<p class="small">© 2026 Dan Collins</p></div></footer></body></html>')


def card(c, depth=0):
    p = "../" * depth
    return (f'<a class="cs" href="{p}case-studies/{c["slug"]}.html" style="{theme_style(c["theme"])}">'
            f'<div class="head"><p class="org">{THEMES[c["theme"]]["label"]}</p><p class="num">{c["card_num"]}</p><p>{c["card_lab"]}</p></div>'
            f'<div class="body"><h3>{c["title"]}</h3><p>{c["card_sum"]}</p><span class="more">Read case study →</span></div></a>')


def case_page(i, c):
    t = c["theme"]
    kp = "".join(f'<div class="kpi"><p class="big">{n}</p><p>{l}</p></div>' for n, l in c["kpis"])
    gl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["glance"])
    secs = scorecard(c["outcome"]) + "".join(f"<section><h2>{h}</h2>{b}</section>" for h, b in c["sections"])
    if c.get("sources"):
        secs += sources(c["sources"])
    prev_c, next_c = CASES[i - 1], CASES[(i + 1) % len(CASES)]
    return (head(f'{c["title"]} | Dan Collins', c["lede"], 1) + header(1) +
            f'<div style="{theme_style(t)}"><section class="band"><div class="wrap"><a class="back" href="../index.html#work">← All case studies</a>'
            f'<p class="meta">{c["meta"]}</p><h1>{c["title"]}</h1><p class="lede">{c["lede"]}</p><div class="kpis">{kp}</div></div></section>'
            f'<div class="wrap"><div class="layout"><aside class="glance"><div class="card"><p class="label">At a glance</p><dl>{gl}</dl></div></aside>'
            f'<article class="story">{secs}</article></div>'
            f'<nav class="next" aria-label="More case studies"><a href="{prev_c["slug"]}.html"><small>Previous</small>{prev_c["title"]}</a>'
            f'<a href="{next_c["slug"]}.html"><small>Next</small>{next_c["title"]}</a></nav></div></div>' + footer())


THEMES_HOME = [
    ("Making services easier to use", "Finding out where people get stuck, fixing it and measuring the difference.",
     ["nhs-app-navigation-redesign", "nhs-app-health-record", "nhs-app-ab-test"]),
    ("Saving money and time at scale", "Changes that cut costs or help many teams deliver faster.",
     ["nhs-app-patient-messaging", "natwest-design-sprints", "nhs-app-native"]),
    ("Launching fast, and knowing when to stop", "New products under pressure, with evidence deciding what gets more investment.",
     ["natwest-covid-loans", "natwest-supply-chain-health", "natwest-connect"]),
    ("Earlier work: growing online sales", "Large website and app launches, at agencies and in-house.",
     ["frog-stagecoach-aa", "volkswagen-configurator"]),
]


def theme_block(title, text, slugs):
    by = {c["slug"]: c for c in CASES}
    items = "".join(
        f'<li><a href="case-studies/{c["slug"]}.html" style="{theme_style(c["theme"])}"><span class="n">{c["card_num"]}</span><span class="l">{c["card_lab"]}</span>'
        f'<span class="t">{c["outcome"]["short"]}</span><span class="o"><b>{THEMES[c["theme"]]["label"]}</b> · {c["outcome"]["kind"]}</span></a></li>'
        for c in (by[x] for x in slugs))
    return f'<section class="theme"><h3>{title}</h3><p>{text}</p><ul>{items}</ul></section>'


EXPERIENCE = [
    ("2022 to now", "Senior Product Manager, NHS England", "NHS App (39.8m registered users). Two navigation redesigns, GP health record, patient messaging, design system and web-to-native re-platforming."),
    ("2019 to 2021", "Product Manager, NatWest Business Banking", "COVID-19 loans, NatWest Connect, zero-to-one discovery and design sprints. Line-managed three PMs, two junior and one mid-weight."),
    ("2017 to 2018", "Digital Product Owner, Volkswagen UK", "Launched the car configurator on web and iOS across London and Wolfsburg."),
    ("2013 to 2016", "Digital Account Director, Frog (formerly Rufus Leonard)", "Stagecoach, The AA, London Business School, Lloyds Bank."),
    ("2010 to 2013", "Account Director, Tribal Worldwide", "Volkswagen UK: responsive platform, configurator and retailer iOS apps."),
    ("2004 to 2010", "Digitas (formerly Kitcatt Nohr), Eclipse Marketing", "Integrated and CRM campaigns for Virgin Holidays, Lexus, WWF and Kia."),
    ("2003", "dunnhumby", "CRM campaigns for Tesco Clubcard."),
]
CERTS = ["PM for AI & Data Science, Udemy, 2026", "Google UX Design, Coursera, 2025", "Service Design, Udemy, 2025",
         "Adobe Experience Manager Practitioner, 2020", "PSPO I, Scrum.org, 2019", "BA (Hons) Business Studies, UWE"]


def track(left, width, colour):
    return f'<div class="track" aria-hidden="true"><i style="left:{left}%;width:{width}%;background:{colour}"></i></div>'


def home():
    # timeline: Jan 2017 to Dec 2026 = 10 years
    tl = (f'<div class="tl"><div><div class="row"><span><b>NHS England</b></span><span>2022 to now</span></div>{track(51, 49, "#005EB8")}</div>'
          f'<div><div class="row"><span><b>NatWest</b></span><span>2019 to 2021</span></div>{track(21, 29, "#5A287D")}</div>'
          f'<div><div class="row"><span><b>Volkswagen UK</b></span><span>2017 to 2018</span></div>{track(0, 20, "#001E50")}</div></div>'
          '<div class="axis" aria-hidden="true"><span>2017</span><span>2022</span><span>2026</span></div>')
    exp = "".join(f'<div><div class="when">{w}</div><div class="what"><b>{r}</b><p>{d}</p></div></div>' for w, r, d in EXPERIENCE)
    certs = "".join(f"<li>{c}</li>" for c in CERTS)
    return (head("Dan Collins | Senior Product Manager", "Senior Product Manager with nearly 10 years improving digital services for the public in large, complex organisations. Case studies from the NHS App, NatWest, Volkswagen and more.", 0)
            + header(0) + '<div class="wrap">'
            '<section class="hero"><div><p class="pill">Senior Product Manager · NHS App</p>'
            '<h1>Better digital services for the public, with the evidence to show it.</h1>'
            '<p class="lede">I\'m a Senior Product Manager with nearly 10 years in product. I start with users and evidence, work well within older systems, regulation and tight constraints, and know the best answer isn\'t always new technology. Sometimes it\'s changing how a service works.</p>'
            '<div class="btns" style="margin-top:28px"><a class="btn blue" href="#work">See the results</a>'
            f'<a class="btn ghost" href="{CONTACT["linkedin"]}">LinkedIn</a></div></div>'
            f'<div class="card"><p class="label">My career in product</p>{tl}'
            '<p class="small" style="margin:18px 0 0">Before that, 12 years at digital agencies including Frog, Tribal Worldwide and Digitas.</p></div></section>'
            '<section class="stats" aria-label="Headline results">'
            '<a class="stat" href="case-studies/nhs-app-navigation-redesign.html"><p class="big">−32%</p><p><b>abandonment on six GP journeys</b></p><p>after the 2023 NHS App redesign. Satisfaction rose 12.4%.</p></a>'
            '<a class="stat" href="case-studies/nhs-app-patient-messaging.html"><p class="big">£1m+</p><p><b>saved every year</b></p><p>by sending GP messages through the app. 1.5m patients reached.</p></a>'
            '<a class="stat" href="case-studies/natwest-covid-loans.html"><p class="big">+16%</p><p><b>business loan applications</b></p><p>after digitising NatWest\'s COVID-19 loan journeys.</p></a>'
            '<a class="stat dark" href="case-studies/natwest-supply-chain-health.html"><p class="big">2 weeks</p><p><b>to stop the wrong product</b></p><p>53 of 1,000 visitors finished it, so we didn\'t scale it.</p></a></section>'
            '<section class="section" id="work"><h2 id="outcomes">What changed because of the work</h2><p class="sub">Eleven case studies in four themes. Short on time? The first in each theme is the one to read.</p>'
            f'<div class="themes">{"".join(theme_block(*t) for t in THEMES_HOME)}</div>'
            '<p class="small" style="margin-top:16px">Results come from team analytics, surveys and reporting at the time. '
            f'NHS App user numbers are from <a href="{STATS}">NHS England\'s November 2026 statistics</a>. I\'m happy to talk through any of them.</p></section>'
            '<section class="section" id="insights"><h2>Insights that changed the plan</h2><p class="sub">Four things the evidence taught us, and what we did about them.</p><div class="grid2 ins">'
            '<div class="card"><h3>People come for care, not categories</h3><p>Card sorting more than 60 services showed that familiar tasks beat broad labels.</p><p><b>So we</b> put tasks like prescriptions and appointments first in the 2026 NHS App redesign.</p></div>'
            '<div class="card"><h3>What people say isn\'t what they do</h3><p>Most of 12 testers said they\'d use our supplier tool. In a live beta, 5% of visitors finished it.</p><p><b>So we</b> stopped it before the bank spent more.</p></div>'
            '<div class="card"><h3>A warning on every page stops working</h3><p>People often look at several parts of their health record in one visit, and repeated warnings lose their impact.</p><p><b>So we</b> kept them for the four most sensitive sections out of seven.</p></div>'
            '<div class="card"><h3>Where a wait happens matters</h3><p>People accept a pause at login, but not once they\'re inside a feature.</p><p><b>So we</b> moved a 2 to 3 second legacy call to login, and users saw no extra delay.</p></div>'
            '</div></section>'
            '<section class="ways" aria-label="How I work">'
            '<div><b>Users and evidence first</b><p>Interviews, usability tests, Adobe Analytics and A/B tests in Adobe Target decide what we build, and when to stop.</p></div>'
            '<div><b>Regulated settings</b><p>Clinical safety, information governance, fraud and risk are part of the work, not blockers to it.</p></div>'
            '<div><b>Teams I don\'t manage</b><p>Delivery across 7 feature teams, a design system used by 8, and three PMs line-managed at NatWest.</p></div>'
            '<div><b>AI in the workflow</b><p>Copilot in agent mode and prompt automation, from discovery to backlog. Next, I want AI in the product itself.</p></div></section>'
            '<section class="section" id="leading"><h2>Leading people and strategy</h2><p class="sub">Senior product work is as much about people and direction as features.</p>'
            '<div class="grid2 lead">'
            '<div class="card"><h3>Coaching PMs</h3><p>At NHS England I coached a PM through discovery for the app\'s home page redesign: setting a measurable target outcome, adding help desk and analytics data, and running a five-day design sprint. By the next project they were running discovery on their own.</p></div>'
            '<div class="card"><h3>Looking after people under pressure</h3><p>I line-managed three PMs through NatWest\'s COVID-19 loan programme. My team stayed long after I left, and our team stayed in the top quartile for staff satisfaction throughout COVID.</p></div>'
            '<div class="card"><h3>Building a PM community</h3><p>I set up a fortnightly lean coffee for product managers at NatWest, with topics chosen by a monthly survey. One demo, connecting GitHub to Slack to flag pull requests, was picked up by about five teams, who reported faster delivery.</p></div>'
            '<div class="card"><h3>Setting strategy</h3><p>In 2022 I wrote the brief, led research sprints and drafted the platform and integration strategy for the NHS App, NHS website and NHS login, then cascaded it to the digital channel teams.</p></div>'
            '</div></section>'
            f'<section class="section" id="experience"><h2>Experience</h2><p class="sub">Product roles since January 2017, after 12 years in digital agencies.</p><div class="exp">{exp}</div>'
            f'<h3 style="margin:40px 0 16px">Training and qualifications</h3><ul class="chips">{certs}</ul></section>'
            '<section class="contact" id="contact"><p class="disp">I\'d love to chat about your role.</p><div class="btns">'
            f'<a class="btn blue" href="{CONTACT["linkedin"]}">Message me on LinkedIn</a>'
            f'<a class="btn ghost" href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></div></section>'
            '</div>' + footer())


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "case-studies"))
    shutil.copy(os.path.join(SRC, "site.css"), os.path.join(OUT, "site.css"))
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(home())
    for i, c in enumerate(CASES):
        with open(os.path.join(OUT, "case-studies", c["slug"] + ".html"), "w") as f:
            f.write(case_page(i, c))
    print("built", OUT, len(CASES), "case studies")


if __name__ == "__main__":
    main()
