#!/usr/bin/env python3
"""Build the answer pages (answer-first pages written for Google and AI search).

Each page is defined in ANSWER_PAGES below: a direct answer, body sections and
FAQs. The FAQs are rendered both as visible text and as FAQPage schema, so the
two never drift apart. Header and footer are copied from an existing plan page.

Run `python3 tools/build_answer_pages.py` from the repo root, then
`python3 tools/build_blog.py` to refresh sitemap.xml and the llms files.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://talkcx.co.uk"
BOOK = "https://calendar.app.google/L8kcdCoEQL7EJN2VA"
UPDATED = "2026-12-08"
UPDATED_NICE = "8 December 2026"

LINK_TEXT = {
    "contact-centre-ai-cost.html": "How much an AI voice agent costs for a UK contact centre",
    "ai-voice-agent-deployment-time.html": "How long an AI voice agent takes to deploy",
    "ai-receptionist-dental-practices.html": "AI receptionist for UK dental practices",
    "pricing.html": "Contact Centre AI pricing and plans",
    "faq.html": "Contact Centre AI FAQ",
    "polyai-reseller.html": "PolyAI Reseller and Delivery",
    "ongoing-support.html": "Ongoing Support and managed service",
    "out-of-hours-ai-call-answering.html": "Out of Hours plan, £100 a month",
    "in-house-ai-receptionist.html": "In-House AI receptionist, £200 a month",
    "connected-ai-booking-agent.html": "Connected AI booking agent, £250 a month",
    "blog/dental-practice-missed-calls.html": "Blog: what happens to the calls your practice misses",
    "blog/business-case-contact-centre-ai.html": "Blog: build the business case in five steps",
    "blog/top-tips-deploying-voice-ai.html": "Blog: top tips for deploying voice AI",
}

ANSWER_PAGES = [
    {
        "slug": "contact-centre-ai-cost.html",
        "nav": "pricing.html",
        "eyebrow": "Contact Centre AI pricing",
        "title": "How Much Does an AI Voice Agent Cost for a UK Contact Centre? | TalkCX",
        "description": "AI voice agents for UK contact centres cost from £625 a month on a 3-year plan, or 20p per voice minute pay as you go. Real prices, worked examples and what's included.",
        "h1": "How much does an AI voice agent cost for a UK contact centre?",
        "answer": "With TalkCX, an AI voice agent for a UK contact centre costs <strong>from £625 a month</strong> on a 3-year plan, which includes 75,000 tokens a year (up to 37,500 minutes of AI voice calls). Larger plans run to £5,000 a month for 600,000 tokens a year. <strong>Pay as you go is 20p per voice minute</strong> or 10p per digital conversation, with no minimum. Single-site local businesses start at £100 a month. Prices exclude VAT.",
        "body": """
      <h2>Contact Centre AI plans and prices</h2>
      <p>Plans are measured in tokens. <strong>One token covers 30 seconds of an AI voice call or one digital conversation</strong> (website chat, WhatsApp or SMS), so a voice minute uses 2 tokens. You can spend your tokens on calls, chat or any mix. The table assumes an average AI call of 3 minutes, which uses 6 tokens.</p>
      <div class="answer-table-wrap">
      <table class="answer-table">
        <thead><tr><th>Plan</th><th>Price</th><th>Tokens a year</th><th>Max voice minutes a year</th><th>3-minute calls a year</th></tr></thead>
        <tbody>
          <tr><td>Pay as you go</td><td>10p a token</td><td>No minimum</td><td>20p a minute</td><td>60p a call</td></tr>
          <tr><td>Panther</td><td>£625 a month</td><td>75,000</td><td>37,500</td><td>12,500</td></tr>
          <tr><td>Jaguar</td><td>£1,250 a month</td><td>150,000</td><td>75,000</td><td>25,000</td></tr>
          <tr><td>Tiger</td><td>£2,500 a month</td><td>300,000</td><td>150,000</td><td>50,000</td></tr>
          <tr><td>Lion</td><td>£5,000 a month</td><td>600,000</td><td>300,000</td><td>100,000</td></tr>
          <tr><td>Enterprise</td><td>On request</td><td>1.2 million and up</td><td>600,000 and up</td><td>200,000 and up</td></tr>
        </tbody>
      </table>
      </div>
      <p>Panther, Jaguar, Tiger and Lion are 3-year plans billed monthly. Every plan and pay as you go works out at the same rate: <strong>10p a token, which is 20p per AI voice minute</strong>. A 90-second order status call costs 30p and a 3-minute call costs 60p. Extra usage above your allowance is charged at the same 10p a token, and nothing stops working.</p>

      <h2>Prices for single-site and local businesses</h2>
      <p>If you run one site with a small front desk rather than a contact centre, local plans are priced per site per month on a 24-month contract with free setup:</p>
      <ul>
        <li><a href="out-of-hours-ai-call-answering.html">Out of Hours</a>: £100 a month, 800 tokens (up to 400 voice minutes) a month.</li>
        <li><a href="in-house-ai-receptionist.html">In-House</a>: £200 a month, 1,600 tokens (up to 800 voice minutes) a month.</li>
        <li><a href="connected-ai-booking-agent.html">Connected</a>: £250 a month, 1,800 tokens (up to 900 voice minutes) a month, connected to your booking system.</li>
      </ul>
      <p>Each extra site is 10% off. A 12-month contract is available with a £295 setup fee.</p>

      <h2>How to estimate the right plan for your contact centre</h2>
      <p>You only need three numbers: how many calls a month you'd like the AI to handle, how long those calls last, and whether you'll also use digital channels.</p>
      <ol>
        <li>Multiply the calls a month by the average call length in minutes.</li>
        <li>Multiply the minutes by 2 to get tokens, then by 12 for a year.</li>
        <li>Pick the plan with the allowance just above that figure.</li>
      </ol>
      <p><strong>Worked example:</strong> 2,000 calls a month at 2.5 minutes is 5,000 voice minutes, or 10,000 tokens a month. That's 120,000 tokens a year, which fits the Jaguar plan (150,000 tokens) at £1,250 a month, leaving 30,000 tokens for growth or webchat.</p>
      <p>The <a href="pricing.html">pricing page</a> has a slider that does this for you.</p>

      <h2>How it compares with your current cost per call</h2>
      <p>The fairest comparison is with your own numbers. Divide your team's total monthly cost (salaries, on-costs, licences and overtime) by the number of calls they handle to get your cost per call, then compare it with 20p per AI voice minute for the call types you'd automate. We're happy to work this through with you on a call, and our blog explains <a href="blog/business-case-contact-centre-ai.html">how to build the business case in five steps</a>.</p>

      <h2>What's included in the price</h2>
      <ul>
        <li>An AI voice agent built on <a href="polyai-reseller.html">PolyAI</a>, designed, set up and supported by TalkCX.</li>
        <li>Voice, website chat, WhatsApp and SMS from the same token allowance.</li>
        <li>Transfers to your team, passing the caller's details along, when a call needs a person.</li>
        <li>Free installation on 3-year plans signed within 3 months of starting pay as you go.</li>
        <li>Move up a plan at any time.</li>
      </ul>
      <p>Connections to your phone system, CRM or booking system are scoped with you before you commit. A <a href="ongoing-support.html">managed service</a>, where we run, tune and report on your agents, is an optional extra. Consultancy such as a readiness assessment or vendor selection is scoped separately for each project.</p>
""",
        "faqs": [
            ("How much does an AI voice agent cost for a UK contact centre?",
             "With TalkCX, plans for contact centres start at £625 a month on a 3-year plan (75,000 tokens a year, up to 37,500 AI voice minutes) and go up to £5,000 a month (600,000 tokens a year). Pay as you go is 20p per voice minute with no minimum. Prices exclude VAT."),
            ("How much does an AI voice agent cost per minute?",
             "20p per minute of AI voice, on pay as you go and on every plan. One token covers 30 seconds of voice and costs 10p. A digital conversation on webchat, WhatsApp or SMS is 10p."),
            ("Is there a setup fee?",
             "Installation is free on 3-year plans signed within 3 months of starting pay as you go, and on 24-month local plans. A 12-month local contract has a £295 setup fee."),
            ("What happens if we go over our allowance?",
             "Nothing stops working. Extra usage is charged at 10p a token (20p a voice minute, 10p a digital conversation), billed monthly. If it happens regularly, we'll suggest the next plan up."),
            ("Can we start small before committing?",
             "Yes. Pay as you go has no minimum, so you can start with one call type and move to a plan once you know your volumes."),
            ("Which AI platform does TalkCX use?",
             "PolyAI. TalkCX is an official PolyAI reseller partner and designs, sets up and supports the agent for you."),
            ("Do prices include VAT?",
             "No. All prices exclude VAT."),
        ],
        "related": ["pricing.html", "ai-voice-agent-deployment-time.html", "blog/business-case-contact-centre-ai.html", "faq.html", "ai-receptionist-dental-practices.html"],
    },
    {
        "slug": "ai-voice-agent-deployment-time.html",
        "nav": None,
        "eyebrow": "Deployment",
        "title": "How Long Does It Take to Deploy an AI Voice Agent in a Call Centre? | TalkCX",
        "description": "A typical AI voice agent deployment in a UK call centre takes about 10 weeks to go-live, then 2 months of tuning. Local businesses can go live in 2 to 4 weeks.",
        "h1": "How long does it take to deploy an AI voice agent in a call centre?",
        "answer": "A typical TalkCX AI voice agent deployment in a contact centre takes <strong>around 10 weeks from kick-off to go-live</strong>, followed by about <strong>2 months of hypercare</strong> while the agent is tuned on live calls. A single-site local business, such as a dental practice, can usually <strong>go live in 2 to 4 weeks</strong>. Integrations with your CRM or booking system and your internal sign-offs are what most often change the timeline.",
        "body": """
      <h2>A typical 10-week plan for an AI call centre agent</h2>
      <p>This is the delivery plan we use for PolyAI voice agents in contact centres. Each phase has a named owner on your side and ours, so nothing waits on an unanswered email.</p>
      <div class="answer-table-wrap">
      <table class="answer-table">
        <thead><tr><th>When</th><th>Phase</th><th>What happens</th></tr></thead>
        <tbody>
          <tr><td>Week 1</td><td>Kick-off</td><td>Agree goals, the first call types, success measures and who signs off what.</td></tr>
          <tr><td>Weeks 1 to 2</td><td>Discovery</td><td>Listen to call recordings, map call flows, agree hand-off rules and list the systems the agent needs.</td></tr>
          <tr><td>Weeks 2 to 3</td><td>Voice and persona</td><td>Choose the voice, greeting, tone and how the agent says it's an AI.</td></tr>
          <tr><td>Weeks 3 to 7</td><td>Build and integrations</td><td>Build the agent on PolyAI, connect your CRM or booking system, and set up the phone connection. Weekly check-ins throughout.</td></tr>
          <tr><td>Weeks 7 to 9</td><td>Testing and UAT</td><td>Functional testing, then your team tests real scenarios and signs off.</td></tr>
          <tr><td>Week 10</td><td>Go/no-go and go-live</td><td>A final checklist, then live calls. Many teams start with a share of calls or one queue.</td></tr>
          <tr><td>Months 1 to 2 after</td><td>Hypercare</td><td>We review calls, tune answers and report on results until the agent is settled.</td></tr>
        </tbody>
      </table>
      </div>

      <h2>The fast track for local businesses: 2 to 4 weeks</h2>
      <p>A single site with a small front desk needs far less. We set up the agent with your opening times, common questions and hand-off rules, you forward calls from your existing number, and it's live. On the <a href="connected-ai-booking-agent.html">Connected plan</a> we also check and connect your booking system, which is usually what decides whether it's closer to 2 weeks or 4.</p>

      <h2>What speeds a deployment up</h2>
      <ul>
        <li><strong>Starting with two or three call types.</strong> A focused first phase goes live sooner and gives you clear results to build on.</li>
        <li><strong>Call recordings and reports early.</strong> They show how customers really ask, which shortens discovery.</li>
        <li><strong>One decision maker.</strong> Someone who can sign off the persona, hand-off rules and go-live.</li>
        <li><strong>Systems access sorted up front.</strong> API access and test accounts for your CRM or booking system.</li>
      </ul>

      <h2>What usually slows it down</h2>
      <ul>
        <li>Integrations with older systems that have no API, or that need a supplier to enable access.</li>
        <li>Phone system changes that sit in a supplier's queue.</li>
        <li>Security, data protection or procurement reviews that start late. Starting them at kick-off avoids most of the delay.</li>
        <li>Adding new call types mid-build. It's better to go live with the first set and add more afterwards.</li>
      </ul>
      <p>For more on getting it right first time, read our <a href="blog/top-tips-deploying-voice-ai.html">top tips for deploying voice AI</a>.</p>
""",
        "faqs": [
            ("How long does it take to deploy an AI voice agent in a call centre?",
             "Around 10 weeks from kick-off to go-live for a typical contact centre deployment with TalkCX, followed by about 2 months of hypercare while the agent is tuned on live calls."),
            ("How quickly can a small business get an AI receptionist live?",
             "Usually 2 to 4 weeks for a single site. Connecting a booking system is what most often decides whether it's nearer 2 weeks or 4."),
            ("What do you need from us to get started?",
             "Access to call reports or recordings, an hour or two with a few team members, and someone who knows your systems."),
            ("Can we start with one call type?",
             "Yes, and we recommend it. Two or three call types is plenty for a first phase. You can add more after go-live."),
            ("Do we need our IT team?",
             "Only for access. We set up the integrations and work with your IT team or phone supplier, so we just need someone who knows your systems."),
            ("What happens after go-live?",
             "About 2 months of hypercare: we review calls, tune the agent and report on results. Ongoing support and growth packages are available after that."),
        ],
        "related": ["polyai-reseller.html", "contact-centre-ai-cost.html", "blog/top-tips-deploying-voice-ai.html", "ongoing-support.html", "faq.html"],
    },
    {
        "slug": "ai-receptionist-dental-practices.html",
        "nav": None,
        "eyebrow": "Dental practices",
        "title": "AI Receptionist for UK Dental Practices: Can AI Answer Your Calls? | TalkCX",
        "description": "Yes, AI can answer a UK dental practice's calls 24/7, take details and book appointments. TalkCX AI receptionists cost £100 to £250 a month per practice.",
        "h1": "Can AI answer phone calls for a dental practice in the UK?",
        "answer": "Yes. An AI receptionist can answer a UK dental practice's calls around the clock, take patient details, answer common questions, pass urgent calls to your team and, when it's connected to your practice system, book, move and cancel appointments. With TalkCX it costs <strong>£100 to £250 a month per practice</strong> on a 24-month plan with free setup, runs on PolyAI, and is usually <strong>live in 2 to 4 weeks</strong>. Prices exclude VAT.",
        "body": """
      <h2>What an AI receptionist does for a dental practice</h2>
      <ul>
        <li>Answers every call, including lunchtimes, evenings, weekends and when the front desk is busy.</li>
        <li>Tells callers it's an AI assistant, and puts them through to a person when they ask.</li>
        <li>Answers common questions: opening times, prices, parking, new patient registration, NHS or private.</li>
        <li>Takes the caller's details and reason for calling, and sends your team a summary.</li>
        <li>Follows your rules for dental emergencies, for example giving your out-of-hours emergency arrangements or NHS 111.</li>
        <li>Books, moves and cancels appointments in your practice management system on the Connected plan.</li>
        <li>Answers website chat, WhatsApp and SMS from the same allowance.</li>
      </ul>

      <h2>Prices for dental practices</h2>
      <div class="answer-table-wrap">
      <table class="answer-table">
        <thead><tr><th>Plan</th><th>Price per practice</th><th>Allowance a month</th><th>Best for</th></tr></thead>
        <tbody>
          <tr><td><a href="out-of-hours-ai-call-answering.html">Out of Hours</a></td><td>£100 a month</td><td>800 tokens, up to 400 voice minutes</td><td>Practices that miss calls when closed</td></tr>
          <tr><td><a href="in-house-ai-receptionist.html">In-House</a></td><td>£200 a month</td><td>1,600 tokens, up to 800 voice minutes</td><td>Overflow when reception is busy, plus out of hours</td></tr>
          <tr><td><a href="connected-ai-booking-agent.html">Connected</a></td><td>£250 a month</td><td>1,800 tokens, up to 900 voice minutes</td><td>Booking, moving and cancelling appointments</td></tr>
        </tbody>
      </table>
      </div>
      <p>All three are 24-month contracts with free setup. A 12-month contract is available with a £295 setup fee. Groups get 10% off each additional practice. Extra usage is 20p per voice minute. One token covers 30 seconds of a call or one digital conversation.</p>

      <h2>What to look for in an AI receptionist for a UK dental practice</h2>
      <p>Whichever provider you choose, these are the things worth checking:</p>
      <ol>
        <li><strong>It sounds natural and says it's an AI.</strong> Patients should know who they're talking to and be able to reach a person.</li>
        <li><strong>It works with your practice management system.</strong> Booking needs a real connection, not a message for someone to re-key. We check your system before you sign.</li>
        <li><strong>Emergencies follow your rules.</strong> You decide what counts as urgent and where those callers go.</li>
        <li><strong>Data protection is covered.</strong> Ask for a data processing agreement and what's recorded and kept. We sign one with every practice.</li>
        <li><strong>A clear monthly price.</strong> Know what's included, what extra calls cost and how long the contract runs.</li>
        <li><strong>A UK partner who sets it up and supports it.</strong> Someone to tune it when your hours, prices or team change.</li>
      </ol>

      <h2>Keep your number, start in weeks</h2>
      <p>You keep your existing practice number and forward calls to the AI when you want it to answer: out of hours, when the lines are busy, or all the time. Most practices are live in 2 to 4 weeks. Read more about <a href="blog/dental-practice-missed-calls.html">what happens to the calls your practice misses</a>.</p>
""",
        "faqs": [
            ("Can AI answer phone calls for a dental practice in the UK?",
             "Yes. An AI receptionist can answer calls 24/7, take patient details, answer common questions, route urgent calls and, when connected to your practice system, book appointments. TalkCX plans cost £100 to £250 a month per practice."),
            ("How much does an AI receptionist cost for a dental practice?",
             "With TalkCX, £100 a month for out of hours, £200 a month for an AI receptionist alongside your team, or £250 a month including appointment booking, per practice on a 24-month plan with free setup. Prices exclude VAT."),
            ("Can the AI book dental appointments?",
             "Yes, on the Connected plan. It books, moves and cancels appointments in your practice management system. It works with many practice and booking systems, and we check yours before you sign."),
            ("Will patients know they're speaking to an AI?",
             "Yes. The agent says it's an AI assistant at the start of the call, and patients can ask for a person."),
            ("How does it handle dental emergencies?",
             "It follows your rules. You decide what counts as urgent, and the agent transfers the call, gives your out-of-hours emergency arrangements or points the caller to NHS 111."),
            ("Do we keep our practice phone number?",
             "Yes. You forward calls from your existing number when you want the AI to answer."),
            ("How long does it take to set up?",
             "Most practices are live in 2 to 4 weeks. Connecting a booking system is what usually decides how long it takes."),
        ],
        "related": ["connected-ai-booking-agent.html", "out-of-hours-ai-call-answering.html", "blog/dental-practice-missed-calls.html", "ai-voice-agent-deployment-time.html", "pricing.html"],
    },
]


def _strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def chrome():
    src = (ROOT / "out-of-hours-ai-call-answering.html").read_text()
    header = re.search(r"<header class=\"site-header\">.*?</header>", src, re.S).group(0)
    footer = re.search(r"<footer class=\"site-footer\">.*?</html>\n?", src, re.S).group(0)
    header = header.replace(' class="active"', "")
    return header, footer


def build(page, header, footer):
    url = f"{SITE}/{page['slug']}"
    nav = header
    if page["nav"]:
        nav = header.replace(f'<a href="{page["nav"]}">', f'<a href="{page["nav"]}" class="active">', 1)
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": page["h1"],
         "description": page["description"], "dateModified": UPDATED, "datePublished": UPDATED,
         "author": {"@type": "Person", "name": "Barny Pinner"},
         "publisher": {"@type": "Organization", "name": "TalkCX", "url": f"{SITE}/"},
         "mainEntityOfPage": url},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in page["faqs"]]},
    ]
    faqs = "\n".join(f'      <div class="card faq-item"><h3>{html.escape(q)}</h3><p>{html.escape(a)}</p></div>'
                     for q, a in page["faqs"])
    related = "".join(f'<li><a href="{u}">{LINK_TEXT[u]} &rarr;</a></li>' for u in page["related"])
    t, d = html.escape(page["title"]), html.escape(page["description"])
    out = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{t}</title>
<meta name="description" content="{d}" />
<link rel="canonical" href="{url}" />
<meta property="og:site_name" content="TalkCX" />
<meta property="og:type" content="article" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}/assets/img/talkcx-logo.png" />
<link rel="icon" href="assets/img/favicon.png" type="image/png" />
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=DM+Sans:wght@400;500;700;800;900&display=swap" />
<link rel="stylesheet" href="assets/css/style.css" />
<script src="assets/js/analytics.js" defer></script>
<script type="application/ld+json">
{json.dumps(schema, indent=1, ensure_ascii=False)}
</script>
</head>
<body>

{nav}

<main>
  <section class="page-hero container">
    <div class="eyebrow blue">{html.escape(page['eyebrow'])}</div>
    <h1>{html.escape(page['h1'])}</h1>
  </section>

  <section class="container blog-section">
    <article class="card post-body">
      <p class="blog-meta">Last updated {UPDATED_NICE} · Barny Pinner, TalkCX</p>
      <div class="answer-box">
        <p class="answer-label">Short answer</p>
        <p>{page['answer']}</p>
      </div>
{page['body']}
    </article>
  </section>

  <section class="container" style="margin-top:20px;">
    <div class="section-head">
      <div class="eyebrow yellow">Questions</div>
      <h2>Common questions</h2>
    </div>
    <div class="grid grid-2 reveal">
{faqs}
    </div>
  </section>

  <section class="container blog-section" style="margin-top:48px;">
    <div class="card post-related">
      <h2>Useful next steps</h2>
      <ul>{related}</ul>
    </div>
  </section>

  <section class="container">
    <div class="cta-band reveal text-center">
      <h2>Want a price for your own calls?</h2>
      <p>Book a free 30-minute call. We'll look at your call volumes and tell you which plan fits, or whether AI fits at all.</p>
      <a href="{BOOK}" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Book a call</a>
    </div>
  </section>
</main>

{footer}"""
    (ROOT / page["slug"]).write_text(out)


if __name__ == "__main__":
    header, footer = chrome()
    for p in ANSWER_PAGES:
        build(p, header, footer)
    print("Built " + ", ".join(p["slug"] for p in ANSWER_PAGES))
