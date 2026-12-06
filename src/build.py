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


CASES = [
    dict(
        slug="nhs-app-gp-journeys", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager",
        title="Redesigning six GP journeys from first principles",
        lede="People use the NHS App to deal with their GP practice. I led a first-principles redesign of the navigation and task flows across six of those journeys.",
        card_num="+12.4%", card_lab="satisfaction", card_sum="Discovery with patients and clinicians, then a new structure for navigation and tasks.",
        kpis=[("+12.4%", "satisfaction"), ("−32%", "abandonment (drop-off)"), ("6", "GP journeys redesigned")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App, 40m+ users"), ("My role", "Senior Product Manager, leading discovery, problem framing and prioritisation"),
                ("Worked with", "Patients, clinical, operational and engineering colleagues"), ("Methods", "Discovery research, usability testing, analytics")],
        sections=[
            ("The situation", "<p>The NHS App has more than 40 million users. Six of its primary care (GP) journeys needed more than small fixes, so rather than tweak one screen at a time we went back to first principles on how people find their way around and complete tasks.</p>"),
            ("What I did", "<ul><li>Led discovery with patients, and with clinical, operational and engineering colleagues, so we understood the problem from every side of the service.</li>"
                           "<li>Framed the problems we found and prioritised which to solve first.</li>"
                           "<li>Redesigned the information architecture: the navigation and the task flows across all six journeys.</li></ul>"),
            ("What happened", bars([("Abandonment before the redesign", "baseline", 100, True), ("Abandonment after", "32% lower", 68, False)],
                                   "Drop-off across the six redesigned GP journeys. Satisfaction rose 12.4% at the same time.")),
            ("What it shows", '<p class="quote">I start with users and evidence. Here that meant doing discovery with patients and clinicians before we redesigned anything.</p>'),
        ]),
    dict(
        slug="nhs-app-patient-inbox", theme="nhs",
        meta="NHS England · NHS App · Senior Product Manager",
        title="An in-app patient inbox, built with a supplier and rolled out practice by practice",
        lede="I owned the NHS App's partnership with Accurx end to end, from requirements and clinical safety sign-off to a phased rollout across GP practices.",
        card_num="1.5m", card_lab="patients reached", card_sum="A vendor partnership owned end to end, from requirements to phased rollout.",
        kpis=[("1.5m", "patients reached"), ("107", "GP practices"), ("£1m+", "annual operational savings")],
        glance=[("Organisation", "NHS England"), ("Product", "NHS App in-app patient inbox"), ("Partner", "Accurx"),
                ("My role", "Owned the vendor partnership end to end"), ("Worked with", "Accurx, clinical safety colleagues and GP practices")],
        sections=[
            ("The situation", "<p>Bringing messages from GP practices into the NHS App meant working with a third-party supplier, Accurx, inside the rules that protect patients and their data.</p>"),
            ("What I did", steps([("1. Requirements", "Agreed what the inbox had to do for patients and practices", False),
                                  ("2. Clinical safety", "Took it through clinical safety sign-off", False),
                                  ("3. Phased rollout", "Rolled out practice by practice, learning as we went", False),
                                  ("4. Scale", "1.5m patients across 107 practices", False)],
                                 "How the inbox went from requirements to rollout.")),
            ("What happened", '<figure class="fig"><div class="dots" role="img" aria-label="107 dots, one for each GP practice in the rollout">' + "<i></i>" * 107 + '</div>'
                              '<figcaption>Each dot is one of the 107 GP practices in the rollout. Together they reach 1.5 million patients and save more than £1m a year in operational costs.</figcaption></figure>'),
            ("What it shows", '<p class="quote">Owning a supplier partnership in a regulated service means owning the safety case and the rollout, not just the requirements.</p>'),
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
        sections=[
            ("The situation", "<p>The NHS App's busiest logged-in journeys were built as Vue.js web views inside the app. Native screens are more usable and more accessible, so we're moving them across.</p>"),
            ("What I'm doing", '<figure class="fig"><div class="flow"><div class="box"><b>6</b>journeys in older Vue.js web views</div><div class="arrow" aria-hidden="true">→</div><div class="box on"><b>~120</b>native iOS and Android screens</div></div>'
                               '<figcaption>Rolled out across 7 feature teams.</figcaption></figure>'
                               "<ul><li>Coordinating the roll-out across 7 feature teams.</li>"
                               "<li>Building accessibility in: dynamic text sizing, high-contrast and dark mode, and the platforms' accessibility APIs.</li></ul>"),
            ("The design system underneath", "<p>I own the NHS App design system: its components, design tokens, documentation, guidance and onboarding for 8 product teams. Through two major programmes, pull requests for bespoke components fell as teams moved onto shared components.</p>"),
            ("Bringing AI into how we work", "<p>I introduced AI-assisted workflows to the team: VS Code and GitHub-based prompt automation with skill.md files, and Microsoft Copilot in agent mode. They've greatly sped up how we get from discovery to backlog.</p>"),
        ]),
    dict(
        slug="natwest-covid-loans", theme="natwest",
        meta="NatWest · Business Banking · Product Manager",
        title="COVID-19 business loans, live within days",
        lede="When the government announced emergency loans for businesses, I digitised NatWest's COVID-19 business loan journeys under acute time pressure.",
        card_num="+16%", card_lab="loan applications", card_sum="Application and fraud-check journeys shipped days after government announcements.",
        kpis=[("+16%", "loan applications vs. the old journey"), ("Days", "from announcement to live"), ("3", "PMs I line-managed")],
        glance=[("Organisation", "NatWest, Business Banking"), ("My role", "Product Manager with full product ownership"),
                ("Worked with", "Product, Legal, Risk, Compliance, Credit and Front Office Transformation"), ("Also", "Line-managed three PMs")],
        sections=[
            ("The situation", "<p>Businesses needed emergency funding quickly. NatWest needed digital loan journeys live within days of each government announcement, with fraud checks built in.</p>"),
            ("What I did", "<ul><li>Shipped the application and fraud-check journeys within days of each government announcement.</li>"
                           "<li>Kept Legal, Risk, Compliance and Credit informed, with risks and mitigations out in the open, so we could move fast and stay compliant.</li></ul>"),
            ("What happened", bars([("Applications before digitisation", "baseline", 86, True), ("Applications after", "+16%", 100, False)],
                                   "Loan applications against the pre-digitisation baseline.")),
            ("What it shows", '<p class="quote">Regulation and speed can go together. We shipped application and fraud-check journeys within days.</p>'),
        ]),
    dict(
        slug="natwest-knowing-when-to-stop", theme="natwest",
        meta="NatWest · Business Banking · Product Manager",
        title="Testing new ideas for small businesses, and knowing when to stop",
        lede="I led zero-to-one discovery on a supply chain health tool for small businesses, took it to public beta, and stopped it when the evidence said to.",
        card_num="8 weeks", card_lab="to a tested concept", card_sum="A zero-to-one tool taken to public beta, then stopped on the evidence.",
        kpis=[("8-week", "design sprint"), ("Public beta", "with an Experian data partnership"), ("Stopped", "when engagement fell short")],
        glance=[("Organisation", "NatWest, Business Banking"), ("My role", "Lead PM for the Small Business R&D programme"),
                ("Partner", "Experian (data)"), ("Methods", "Hypothesis validation, rapid prototyping, lab testing, diary studies")],
        sections=[
            ("The situation", "<p>NatWest wanted to understand what it could offer small businesses beyond payments. I led continuous discovery sprints to find out, measuring market fit before anyone built an investment case.</p>"),
            ("What I did", steps([("Sprint", "8-week design sprint to validate the hypothesis", False),
                                  ("Prototype", "Rapid prototypes tested with business customers", False),
                                  ("Partner", "Data partnership with Experian", False),
                                  ("Beta", "Scaled to a public beta", False),
                                  ("Stop", "Stopped when engagement fell short of research predictions", True)],
                                 "The Supply Chain Health Tool, from idea to decision.")),
            ("The wider programme", "<p>Across the Small Business R&D programme we validated, and then de-prioritised, several concepts at Alpha. What we learned fed directly into Business Banking strategy.</p>"),
            ("What it shows", '<p class="quote">I\'d rather learn early than keep building something people don\'t use.</p>'),
        ]),
    dict(
        slug="volkswagen-configurator", theme="vw",
        meta="Volkswagen UK · Tribal Worldwide and in-house",
        title="The Volkswagen car configurator, from both sides of the table",
        lede="I worked on Volkswagen UK's digital platform twice: first at its agency, Tribal Worldwide, then in-house as Digital Product Owner, launching the car configurator on volkswagen.co.uk and iOS.",
        card_num="Web + iOS", card_lab="configurator launch", card_sum="An MVP shaped by research, delivered by teams in London and Wolfsburg.",
        kpis=[("2", "countries' delivery teams"), ("Web + iOS", "configurator launch"), ("Every", "UK franchised retailer on the iOS app")],
        glance=[("Organisation", "Volkswagen UK, Passenger Cars"), ("Roles", "Senior Account Manager and Account Director at Tribal Worldwide (2010 to 2013); Digital Product Owner (2017 to 2018)"),
                ("Worked with", "Agency teams, VW UK IT, compliance, product marketing, VW Group roll-out team in Wolfsburg"), ("Methods", "Evaluative research, MoSCoW prioritisation, backlog ownership")],
        sections=[
            ("Agency side, 2010 to 2013", "<p>At Tribal Worldwide I oversaw the account's move from a single desktop website to a responsive platform and a consumer iOS app, the Volkswagen UK Car Configurator. We also rolled out a national retailer iOS app to every franchised Volkswagen retailer in the UK, and kept improving the sales performance of volkswagen.co.uk with strategy, UX and design leads.</p>"),
            ("In-house, 2017 to 2018", '<figure class="fig"><div class="flow"><div class="box"><b>London</b>UK delivery team</div><div class="arrow" aria-hidden="true">↔</div><div class="box on"><b>Wolfsburg</b>VW Group roll-out team</div></div><figcaption>One backlog, two countries.</figcaption></figure>'
                                       "<ul><li>Led product to launch the configurator on volkswagen.co.uk and iOS.</li>"
                                       "<li>Shaped the MVP with MoSCoW prioritisation, based on evaluative user research and technical feasibility.</li>"
                                       "<li>Owned the backlog across the agency team, local IT, compliance, product marketing and the Group team in Wolfsburg.</li></ul>"),
            ("What it shows", '<p class="quote">I\'ve been the agency and the client on the same product, so I know what each side needs from the other.</p>'),
        ]),
    dict(
        slug="frog-stagecoach-aa", theme="frog",
        meta="Frog (formerly Rufus Leonard) · Digital Account Director",
        title="Website redesigns that sold more bus tickets and breakdown cover",
        lede="At Frog I led several brands through digital transformation, including the redesigns of stagecoachbus.com and theAA.com.",
        card_num="+50%", card_lab="AA Breakdown conversion", card_sum="Redesigns of stagecoachbus.com and theAA.com that grew conversion and revenue.",
        kpis=[("+23%", "Stagecoach conversion"), ("£630k", "extra Stagecoach ticket revenue"), ("+50%", "AA Breakdown conversion")],
        glance=[("Agency", "Frog (formerly Rufus Leonard)"), ("Clients", "Stagecoach, The AA, London Business School, Lloyds Bank"),
                ("My role", "Digital Account Director and project lead"), ("Recognition", "Sitecore 2015 Experience Awards: Best use of contextual intelligence")],
        sections=[
            ("The situation", "<p>Both brands needed large website platform rebuilds. I led the projects, the internal teams and the relationship with board-level client sponsors.</p>"),
            ("Stagecoach UK Bus", bars([("Conversion rate", "+23%", 23 / 50 * 100, False), ("Ticket revenue (£630k)", "+30%", 30 / 50 * 100, False)],
                                       "In the six weeks after stagecoachbus.com relaunched in December 2015. The project won Best use of contextual intelligence at the Sitecore 2015 Experience Awards.")),
            ("The AA", bars([("Conversion rate", "+50%", 100, False), ("Revenue", "+23%", 46, False), ("Average transaction value", "+5%", 10, False)],
                            "Across Breakdown products after theAA.com relaunched in May 2016.")),
            ("What it shows", '<p class="quote">Before I moved in-house, I spent years making sure big platform launches paid off for the business.</p>'),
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


def card(c, depth=0, wide=False):
    p = "../" * depth
    return (f'<a class="cs{" wide" if wide else ""}" href="{p}case-studies/{c["slug"]}.html" style="{theme_style(c["theme"])}">'
            f'<div class="head"><p class="org">{THEMES[c["theme"]]["label"]}</p><p class="num">{c["card_num"]}</p><p>{c["card_lab"]}</p></div>'
            f'<div class="body"><h3>{c["title"]}</h3><p>{c["card_sum"]}</p><span class="more">Read case study →</span></div></a>')


def case_page(i, c):
    t = c["theme"]
    kp = "".join(f'<div class="kpi"><p class="big">{n}</p><p>{l}</p></div>' for n, l in c["kpis"])
    gl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["glance"])
    secs = "".join(f"<section><h2>{h}</h2>{b}</section>" for h, b in c["sections"])
    prev_c, next_c = CASES[i - 1], CASES[(i + 1) % len(CASES)]
    return (head(f'{c["title"]} | Dan Collins', c["lede"], 1) + header(1) +
            f'<div style="{theme_style(t)}"><section class="band"><div class="wrap"><a class="back" href="../index.html#work">← All case studies</a>'
            f'<p class="meta">{c["meta"]}</p><h1>{c["title"]}</h1><p class="lede">{c["lede"]}</p><div class="kpis">{kp}</div></div></section>'
            f'<div class="wrap"><div class="layout"><aside class="glance"><div class="card"><p class="label">At a glance</p><dl>{gl}</dl></div></aside>'
            f'<article class="story">{secs}</article></div>'
            f'<nav class="next" aria-label="More case studies"><a href="{prev_c["slug"]}.html"><small>Previous</small>{prev_c["title"]}</a>'
            f'<a href="{next_c["slug"]}.html"><small>Next</small>{next_c["title"]}</a></nav></div></div>' + footer())


EXPERIENCE = [
    ("2022 to now", "Senior Product Manager, NHS England", "NHS App (40m+ users). Logged-in services, design system and web-to-native re-platforming."),
    ("2019 to 2021", "Product Manager, NatWest Business Banking", "COVID-19 response, zero-to-one discovery and R&D. Line-managed three PMs."),
    ("2017 to 2018", "Digital Product Owner, Volkswagen UK", "Launched the car configurator on web and iOS across London and Wolfsburg."),
    ("2013 to 2017", "Digital Account Director, Frog (formerly Rufus Leonard)", "Stagecoach, The AA, London Business School, Lloyds Bank."),
    ("2010 to 2013", "Account Director, Tribal Worldwide", "Volkswagen UK: responsive platform, configurator and retailer iOS apps."),
    ("2002 to 2010", "Digitas (formerly Kitcatt Nohr), Eclipse Marketing, dunnhumby", "Integrated and CRM campaigns for Virgin Holidays, Lexus, WWF, Kia and Tesco Clubcard."),
]
CERTS = ["PM for AI & Data Science, Udemy, 2026", "Google UX Design, Coursera, 2025", "Service Design, Udemy, 2025",
         "Adobe Experience Manager Practitioner, 2020", "PSPO I, Scrum.org, 2019", "BA (Hons) Business Studies, UWE"]


def track(left, width, colour):
    return f'<div class="track" aria-hidden="true"><i style="left:{left}%;width:{width}%;background:{colour}"></i></div>'


def home():
    # timeline: Dec 2016 to Dec 2026 = 10 years
    tl = (f'<div class="tl"><div><div class="row"><span><b>NHS England</b></span><span>2022 to now</span></div>{track(51, 49, "#005EB8")}</div>'
          f'<div><div class="row"><span><b>NatWest</b></span><span>2019 to 2021</span></div>{track(21, 29, "#5A287D")}</div>'
          f'<div><div class="row"><span><b>Volkswagen UK</b></span><span>2017 to 2018</span></div>{track(0, 20, "#001E50")}</div></div>'
          '<div class="axis" aria-hidden="true"><span>2017</span><span>2022</span><span>2026</span></div>')
    cells = '<i></i>' * 8 + '<i class="off"></i>' * 2
    exp = "".join(f'<div><div class="when">{w}</div><div class="what"><b>{r}</b><p>{d}</p></div></div>' for w, r, d in EXPERIENCE)
    certs = "".join(f"<li>{c}</li>" for c in CERTS)
    return (head("Dan Collins | Senior Product Manager", "Senior Product Manager with nearly 10 years improving digital services for the public in large, complex organisations. Case studies from the NHS App, NatWest, Volkswagen and more.", 0)
            + header(0) + '<div class="wrap">'
            '<section class="hero"><div><p class="pill">Senior Product Manager · NHS App</p>'
            '<h1>Better digital services for the public, in big, complex organisations.</h1>'
            '<p class="lede">I\'m a Senior Product Manager with nearly 10 years in product. I start with users and evidence, work well within older systems, regulation and tight constraints, and know the best answer isn\'t always new technology. Sometimes it\'s changing how a service works.</p>'
            '<div class="btns" style="margin-top:28px"><a class="btn blue" href="#work">See case studies</a>'
            f'<a class="btn ghost" href="{CONTACT["linkedin"]}">LinkedIn</a></div></div>'
            f'<div class="card"><p class="label">My career in product</p>{tl}'
            '<p class="small" style="margin:18px 0 0">Before that, 15 years at digital agencies including Frog, Tribal Worldwide and Digitas.</p></div></section>'
            '<section class="stats" aria-label="Highlights">'
            f'<div class="stat"><p>NHS App users</p><p class="big">40m+</p><div class="cells" aria-hidden="true">{cells}</div></div>'
            '<div class="stat ring"><svg width="76" height="76" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.9" fill="none" stroke="#E2E8F0" stroke-width="4"/><circle cx="18" cy="18" r="15.9" fill="none" stroke="#2446C7" stroke-width="4" stroke-dasharray="32 100" transform="rotate(-90 18 18)"/></svg>'
            '<div><p class="big" style="margin:0">−32%</p><p>drop-off on GP journeys</p></div></div>'
            '<div class="stat"><p>Patients reached by the inbox</p><p class="big">1.5m</p><p style="margin-top:8px;color:#475569">across <b>107</b> GP practices</p></div>'
            '<div class="stat dark"><p>Annual operational savings</p><p class="big">£1m+</p><p style="margin-top:8px">from the in-app patient inbox</p></div></section>'
            '<section class="section" id="work"><h2>Case studies</h2><p class="sub">Each one takes on the colours of the organisation I did the work for.</p>'
            f'<div class="grid3">{"".join(card(c, wide=(len(CASES) % 3 == 1 and i == len(CASES) - 1)) for i, c in enumerate(CASES))}</div></section>'
            '<section class="ways" aria-label="How I work">'
            '<div><b>Users and evidence first</b><p>Interviews, usability tests, Adobe Analytics and A/B tests in Adobe Target decide what we build, and when to stop.</p></div>'
            '<div><b>Regulated settings</b><p>Clinical safety, information governance, fraud and risk are part of the work, not blockers to it.</p></div>'
            '<div><b>Teams I don\'t manage</b><p>Delivery across 7 feature teams, a design system used by 8, and three PMs line-managed at NatWest.</p></div>'
            '<div><b>AI in the workflow</b><p>Copilot in agent mode and prompt automation, from discovery to backlog. Next, I want AI in the product itself.</p></div></section>'
            f'<section class="section" id="experience"><h2>Experience</h2><p class="sub">Product roles since December 2016, after 15 years in digital agencies.</p><div class="exp">{exp}</div>'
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
