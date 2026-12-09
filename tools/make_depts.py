"""Builds hiring.html, pr.html, sales.html and ops.html from marketing.html (7 Dec 2026).

marketing.html is the finished pattern; every other department page is the same file with that
department's colour (from GROUPS in index.html), words, Work items and branch swapped in. So a fix
to marketing.html's code reaches the other four by running this again:

    python -I -X utf8 tools/make_depts.py

9 Dec 2026: every department page also has sections under the app (what Allya runs there, one job
start to finish, example work, the check, your part, questions, price, the start box, the footer).
Their words live in tools/dept_sections.py; this script writes marketing's into marketing.html first,
then each department's into its own page.

Every answer below comes from Content/allya-messaging.md. The website sells the vision (8 Dec
2026): no "live", "on the way" or "roadmap" labels, every dot is something Allya does. What runs
today is said on the onboarding call, never here. No WhatsApp, no invented people, no dollar
prices, proof only from the canon's proof bank, and no promise nobody can keep (press coverage).
"""
import importlib.util, json, pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
# the sections' words (python -I leaves this folder off the import path, so load it by its file)
sys.dont_write_bytecode = True  # no __pycache__ left in tools/
_spec = importlib.util.spec_from_file_location("dept_sections", BASE / "tools" / "dept_sections.py")
DS = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(DS)

# marketing.html is the template, so its own sections are written into it first
_mk = BASE / "marketing.html"
_raw = _mk.read_text(encoding="utf-8")
TPL = DS.swap(_raw, "marketing")
if TPL != _raw:
    _mk.write_text(TPL, encoding="utf-8", newline="\n")
    print("marketing.html  sections written")

# ---------------------------------------------------------------- shared answers
PROOF_STEPS = ["One marketing client launched 13 campaigns in their first month.",
               "An ops client had 28 tasks done in 30 days.",
               "About 85% of the work is agents and 15% our operators, and we show you that split."]
COST = {"lead": "₹1,000 a month for initial customers, plus a price per job.", "steps": [
    "Every job shows its price in rupees before it runs, and runs only when you approve it.",
    "You're billed once, at month end, and you can set a monthly limit.",
    "The first week is free. That covers the ₹1,000; jobs are paid from day one."]}
PROOF = {"lead": "Here's what our clients have seen so far.", "steps": PROOF_STEPS}
FALLBACK = {"cta": True, "lead": "Good question. The honest answer depends on your company.",
            "steps": ["Hand me your first task and I'll show you, on your own brain."]}


def checks(expert, extra):
    return {"work": "expert", "lead": f"Agents do most of it, {expert} checks what matters, and you have the last word.", "steps": [
        "About 85% of the work is done by agents.",
        f"The precision-critical 15% is checked by {expert}, one of our own people (our staff, not outsourced), before it reaches you.",
        extra]}


def notyet(lead, what, scope="Tell me on your onboarding call what else matters to you."):
    """Asked about something outside the department: say what Allya does there, promise nothing new."""
    return {"cta": True, "lead": lead, "steps": [
        what, scope, "Hand me your first task and I'll show you what I'd do with it."]}


def approve_ans(what, work):
    return {"tag": "you", "work": work, "lead": "This is what “waiting on you” looks like.", "steps": [
        what, "It won't go out until you approve it. That's true of everything I make.",
        "It's at the top of Work. Open it and read it."]}


# ---------------------------------------------------------------- the four departments
DEPTS = {
# ================================================================ HIRING (gold)
"hiring": dict(
    name="Hiring", col="#d9a441", expert="your hiring expert", pill="hiring expert",
    status="Runs your hiring, from the first post to the first week",
    intro="Hiring, opened up. Ask me exactly what I'd do for yours, or touch any dot.",
    placeholder="Ask what Allya would do for your hiring…",
    kids=[["role", "Job descriptions", "live", 1], ["story", "Why join", "live", 0.62, "Why would anyone join us?"],
          ["sourcing", "Sourcing", "live", 1], ["approve", "Approve the hiring post", "you", 0.6],
          ["post", "Hiring post", "live", 1], ["screen", "Screening", "live", 0.62],
          ["interviews", "Interviews", "live", 1], ["offer", "Offers", "live", 0.6], ["onboard", "First week", "live", 1, "What about a new hire's first week?"]],
    start_work=["hirepost", "jd", "screen", "published"],
    A={
        "overview": {"work": "hirepost",
            "lead": "I run your hiring, from the first post to a new hire's first week.", "steps": [
            "I write your hiring post and the job description from your company's brain, in your voice.",
            "I find people worth talking to, sort the applications, book the interviews and draft the offer.",
            "Your hiring expert checks what matters, and nobody is contacted without your yes."]},
        "post": {"work": "hirepost", "lead": "I write your hiring post and publish it on LinkedIn when you say yes.", "steps": [
            "I write it from your brain: what you're building, why it matters, who you need.",
            "It sounds like your other posts, because it starts from the same place.",
            "You approve, edit or drop it. Nothing posts without your yes."]},
        "story": {"work": "story", "lead": "I tell people why your company is worth joining, in words you've already approved.", "steps": [
            "Onboarding captures what you do and why it matters.",
            "Every hiring post starts from that, so it never reads like a job board ad.",
            "When something changes, tell me once."]},
        "role": {"work": "jd", "lead": "I write the job description from what the company actually needs.", "steps": [
            "You tell me the role in a line.",
            "I draft the description: the work, the first 90 days, what good looks like.",
            "Your hiring expert checks it, and you approve it before it goes anywhere."]},
        "sourcing": {"work": "sourcing", "lead": "I find people worth talking to, and tell you why each one fits.", "steps": [
            "I look for people whose work matches the role.",
            "Each name comes with a line on why.",
            "Nobody gets a message until you approve it."]},
        "screen": {"work": "screen", "lead": "I read every application, so you only meet the people worth meeting.", "steps": [
            "I sort applications against what you said the role needs.",
            "Your hiring expert checks the shortlist.",
            "You see a short list, with the reason for each name."]},
        "interviews": {"work": "interviews", "lead": "I book the interviews and brief you before each one.", "steps": [
            "I find times that work on your Google Calendar and book them.",
            "Before each one, a short note: who they are and what to ask.",
            "After it, tell me what you thought, and it goes into your brain."]},
        "offer": {"work": "offer", "lead": "I draft the offer letter. The call stays yours.", "steps": [
            "I draft it from what you've agreed with the person.",
            "Your hiring expert checks it before you see it.",
            "Nothing is sent without your yes."]},
        "onboard": {"work": "onboarding", "lead": "I get a new hire's first week ready before they arrive.", "steps": [
            "A first-week plan, written from your brain.",
            "Where things live, who to ask, what's already been decided.",
            "So they don't have to ask you everything twice."]},
        "approve": approve_ans("Your hiring post is written and ready for LinkedIn.", "hirepost"),
        "myself": {"lead": "Three things, and none of them is admin.", "steps": [
            "A 3–5 minute onboarding, once.",
            "Tell me the role, and approve, edit or drop what I draft.",
            "Meet the people and make the call. That part stays yours."]},
        "checks": checks("your hiring expert", "Nobody is contacted, and nothing is sent, without your yes."),
        "cost": COST,
        "start": {"work": "hirepost", "lead": "Today. Onboarding takes 3–5 minutes.", "steps": [
            "Onboarding builds your company's brain.",
            "LinkedIn connects right after, and your hiring post is drafted for you to approve.",
            "Tell me the role in a line, and the job description follows."]},
        "chatgpt": {"lead": "Every AI tool hands you a plan. I hand you the finished work.", "steps": [
            "ChatGPT writes a job post, and you still have to publish it, share it and keep track of who replied.",
            "I write it from your brain, a person on our team checks what matters, you approve, and I publish.",
            "And I already know your company, so you never explain it twice."]},
        "proof": PROOF,
        "hiring": {"lead": "Hiring is everything above this dot.", "steps": [
            "Each dot is something I run for you: the hiring post, job descriptions, sourcing, screening, interviews, offers and the first week.",
            "Why anyone should join sits under all of them, so every post sounds like you.",
            "Touch any of them and I'll tell you exactly what I'd do."]},
        "co": {"lead": "That's your company, the root of everything.", "steps": [
            "Every hiring post starts from what's here, so the people you want hear the same story your customers do."]},
        "notyet": notyet("I run hiring from the first post to a new hire's first week.",
                         "The hiring post, the job description, sourcing, screening, interviews and the offer."),
        "fallback": FALLBACK,
    },
    questions=[["overview", "What exactly will you do?"], ["myself", "What do I still do myself?"],
               ["checks", "Who checks the work?"], ["cost", "What does it cost?"],
               ["chatgpt", "Is this just ChatGPT?"], ["start", "How fast can I start?"], ["proof", "Has anyone used it?"],
               ["post", "Hiring post"], ["role", "Job descriptions"], ["screen", "Screening"]],
    rules=[
        ["notyet", r"/(whats ?app|naukri|indeed|payroll|background check|\bats\b|greenhouse|lever\b|visa)/i"],
        ["cost", r"/(cost|price|pricing|₹|rupee|\brs\.?\b|pay\b|fee|charge|expensive|how much|bill)/i"],
        ["chatgpt", r"/(chat ?gpt|\bgpt\b|claude|gemini|\bai tool|\bllm\b|copilot)/i"],
        ["post", r"/(linked ?in|hiring post|\bposts?\b|announce|we.?re hiring)/i"],
        ["role", r"/(job desc|\bjd\b|description|\brole\b)/i"],
        ["interviews", r"/(interview|calendar|schedul)/i"],
        ["offer", r"/(offer|salary|\bcomp\b|compensation|negotiat|equity|esop)/i"],
        ["onboard", r"/(new hire|first (week|day)|onboard(ing)? (a|the|new|my|someone))/i"],
        ["screen", r"/(screen|resume|résumé|\bcvs?\b|applica|shortlist)/i"],
        ["sourcing", r"/(sourc|find (people|candidates|talent|someone)|candidates?|talent|headhunt|recruit)/i"],
        ["myself", r"/(myself|my part|my job|what do i|do i (still|have|need)|my time)/i"],
        ["checks", r"/(check|review|quality|approv|human|expert|operator|mistake|wrong|control)/i"],
        ["start", r"/(start|onboard|set ?up|how (long|fast|soon)|begin|sign ?up)/i"],
        ["proof", r"/(proof|result|client|customer|used it|work for|case stud|anyone)/i"],
        ["story", r"/(why join|culture|employer|story|brand|attract)/i"],
        ["overview", r"/(what (will|would|do|can) you|hiring|\bhire|help)/i"],
    ],
    work={
        "hirepost": {"sec": "needs", "short": "Your hiring post",
            "text": "Your hiring post is written from your brain, ready for LinkedIn. Read it before it goes?",
            "draft": "We're hiring an engineer to own the part of the product our customers touch every day. Here's what we're building, what's hard about it, and what you'd ship in your first month."},
        "jd": {"sec": "running", "title": "Job description: sales lead", "meta": "your hiring expert checks it", "kind": "expert"},
        "screen": {"sec": "running", "title": "12 applications sorted against the role", "meta": "agent · shortlist with reasons"},
        "published": {"sec": "shipped", "title": "Hiring post published on LinkedIn", "meta": "agent · Thursday 10:05am"},
        "story": {"sec": "shipped", "title": "Why-join story set: every hiring post follows it", "meta": "agent · from your onboarding"},
        "sourcing": {"sec": "running", "title": "8 people who match the role, each with a reason", "meta": "agent · nobody contacted yet"},
        "interviews": {"sec": "running", "title": "3 interviews booked, a note for each", "meta": "agent"},
        "offer": {"sec": "running", "title": "Offer letter drafted", "meta": "your hiring expert checks it", "kind": "expert"},
        "onboarding": {"sec": "running", "title": "First-week plan for your next hire", "meta": "agent · from your brain"},
        "expert": {"sec": "running", "title": "Offer letter for your new engineer", "meta": "your hiring expert checks it before you see it", "kind": "expert"},
    },
),
# ================================================================ PR (violet)
"pr": dict(
    name="PR", col="#a78bda", expert="your PR expert", pill="PR expert",
    status="Gets your company talked about",
    intro="PR, opened up. Ask me exactly what I'd do for yours, or touch any dot.",
    placeholder="Ask what Allya would do for your PR…",
    kids=[["angles", "Story angles", "live", 1], ["voice", "Founder posts", "live", 0.62],
          ["list", "Media list", "live", 1], ["approve", "Approve the founder post", "you", 0.6],
          ["news", "Announcements", "live", 1], ["pitches", "Pitches", "live", 0.62],
          ["coverage", "Coverage", "live", 1], ["press", "Press kit", "live", 0.6]],
    start_work=["founderpost", "pitch", "angles", "published"],
    A={
        "overview": {"work": "founderpost",
            "lead": "I get your company talked about: posts in your name, announcements and the press.", "steps": [
            "I write founder posts and announcements from your company's brain, and publish them once you approve.",
            "I find the story angles, build your media list, pitch reporters, track coverage and keep your press kit current.",
            "Your PR expert checks anything that goes to a reporter, and nothing goes out without your yes."]},
        "voice": {"work": "founderpost", "lead": "I write posts in your name about what you've learned, and publish them when you say yes.", "steps": [
            "I pick what's worth saying from your brain: a decision, a mistake, a number you're proud of.",
            "I write it in your voice, not a press-release voice.",
            "You approve, edit or drop it. Nothing posts without your yes."]},
        "news": {"work": "announce", "lead": "When something happens, I write the announcement and post it on LinkedIn.", "steps": [
            "A launch, a new customer, a new hire: tell me in a line.",
            "I write it from your brain, so the facts are right.",
            "You approve it, and it goes out."]},
        "angles": {"work": "angles", "lead": "I find the stories in your company that a reporter would actually want.", "steps": [
            "I look through your brain for what's new, surprising or useful.",
            "Each angle comes with why it matters now.",
            "You pick the ones worth pitching."]},
        "list": {"work": "medialist", "lead": "I build a list of the reporters who cover your space.", "steps": [
            "Who writes about your market, and what they wrote last.",
            "Your PR expert checks the list.",
            "Nobody is contacted until you say so."]},
        "pitches": {"work": "pitch", "lead": "I write a short pitch for each reporter, not one email for all of them.", "steps": [
            "Each pitch starts from what that reporter covers.",
            "Your PR expert checks every pitch before you see it.",
            "You approve each one before it's sent."]},
        "coverage": {"work": "coverage", "lead": "I keep track of what's written about you, and what came of it.", "steps": [
            "Every mention, in one place.",
            "What it did for you goes into your brain.",
            "So the next pitch knows what worked."]},
        "press": {"work": "presskit", "lead": "I keep a press kit that's always up to date.", "steps": [
            "Your story, the facts and the numbers you're happy to share.",
            "Written from your brain, so it changes when your company does.",
            "You approve it before anyone sees it."]},
        "approve": approve_ans("Thursday's founder post is written and ready for LinkedIn.", "founderpost"),
        "myself": {"lead": "Three things, and none of them is chasing reporters.", "steps": [
            "A 3–5 minute onboarding, once.",
            "Approve, edit or drop what I draft. Nothing goes out in your name without your yes.",
            "Give the interview when one comes. That part stays yours."]},
        "checks": checks("your PR expert", "Nothing goes out in your name without your yes."),
        "cost": COST,
        "start": {"work": "founderpost", "lead": "Today. Onboarding takes 3–5 minutes.", "steps": [
            "Onboarding builds your company's brain.",
            "LinkedIn connects right after, and your first founder post is drafted for you to approve.",
            "The story angles for the press come from the same brain."]},
        "chatgpt": {"lead": "Every AI tool hands you a plan. I hand you the finished work.", "steps": [
            "ChatGPT writes a press release, and you still have to find the reporters, send it and follow up.",
            "I write from your brain, your PR expert checks what matters, you approve, and I publish or pitch it.",
            "And I already know your company, so you never explain it twice."]},
        "proof": PROOF,
        "pr": {"lead": "PR is everything above this dot.", "steps": [
            "Each dot is something I run for you: founder posts, announcements, story angles, a media list, pitches, coverage and a press kit.",
            "Your PR expert checks anything that goes to a reporter.",
            "Touch any of them and I'll tell you exactly what I'd do."]},
        "co": {"lead": "That's your company, the root of everything.", "steps": [
            "Every post and pitch starts from what's here, so reporters hear the same story your customers do."]},
        "notyet": notyet("I get you talked about by earning it, not buying it.",
                         "Founder posts, announcements, and pitches to the reporters who cover your space.",
                         "Nobody can promise coverage, and I won't."),
        "fallback": FALLBACK,
    },
    questions=[["overview", "What exactly will you do?"], ["myself", "What do I still do myself?"],
               ["checks", "Who checks the work?"], ["cost", "What does it cost?"],
               ["chatgpt", "Is this just ChatGPT?"], ["start", "How fast can I start?"], ["proof", "Has anyone used it?"],
               ["voice", "Founder posts"], ["pitches", "Pitching reporters"], ["news", "Announcements"]],
    rules=[
        ["notyet", r"/(whats ?app|twitter|\bx\b|wire|newswire|guarantee|paid (media|placement)|\btv\b|podcast)/i"],
        ["cost", r"/(cost|price|pricing|₹|rupee|\brs\.?\b|pay\b|fee|charge|expensive|how much|bill)/i"],
        ["chatgpt", r"/(chat ?gpt|\bgpt\b|claude|gemini|\bai tool|\bllm\b|copilot)/i"],
        ["press", r"/(press kit|media kit|press release)/i"],
        ["pitches", r"/(pitch|reach out|email (a |the )?(reporter|journalist))/i"],
        ["list", r"/(reporter|journalist|media list|publication|press list|outlet)/i"],
        ["coverage", r"/(coverage|mention|featured|article|written about)/i"],
        ["news", r"/(announce|launch|funding|raised|\bnews\b)/i"],
        ["voice", r"/(linked ?in|founder post|thought leader|personal brand|\bposts?\b|my name|my voice)/i"],
        ["angles", r"/(angle|story|stories|what to say)/i"],
        ["myself", r"/(myself|my part|my job|what do i|do i (still|have|need)|my time)/i"],
        ["checks", r"/(check|review|quality|approv|human|expert|operator|mistake|wrong|control)/i"],
        ["start", r"/(start|onboard|set ?up|how (long|fast|soon)|begin|sign ?up)/i"],
        ["proof", r"/(proof|result|client|customer|used it|work for|case stud|anyone)/i"],
        ["overview", r"/(what (will|would|do|can) you|\bpr\b|press|media|help)/i"],
    ],
    work={
        "founderpost": {"sec": "needs", "short": "Thursday's founder post",
            "text": "Thursday's founder post is written from a decision you made last week. Read it before it goes?",
            "draft": "We almost shipped the feature everyone asked for. We didn't, and here's the one question that changed our minds."},
        "pitch": {"sec": "running", "title": "Pitches for 3 reporters who cover your market", "meta": "your PR expert checks them", "kind": "expert"},
        "angles": {"sec": "running", "title": "4 story angles from this month", "meta": "agent · waiting for your pick"},
        "published": {"sec": "shipped", "title": "Founder post published on LinkedIn", "meta": "agent · Monday 8:40am"},
        "announce": {"sec": "running", "title": "Announcement: your new customer", "meta": "agent · drafting from your brain"},
        "medialist": {"sec": "running", "title": "Media list: 20 reporters in your space", "meta": "your PR expert checks it", "kind": "expert"},
        "coverage": {"sec": "shipped", "title": "2 mentions logged, and what they brought in", "meta": "agent · into your brain"},
        "presskit": {"sec": "running", "title": "Press kit, updated with this quarter's facts", "meta": "agent · you approve it"},
        "expert": {"sec": "running", "title": "Pitch to a reporter at a business daily", "meta": "your PR expert checks it before you see it", "kind": "expert"},
    },
),
# ================================================================ SALES (teal)
"sales": dict(
    name="Sales", col="#5fbfa8", expert="our operator", pill="operator",
    status="Finds your buyers, writes to them, follows up",
    intro="Sales, opened up. Ask me exactly what I'd do for yours, or touch any dot.",
    placeholder="Ask what Allya would do for your sales…",
    kids=[["icp", "Who you sell to", "live", 1, "How do you know who I sell to?"], ["leads", "Lead lists", "live", 0.62],
          ["outreach", "Outreach emails", "live", 1], ["approve", "Approve batch 3", "you", 0.6],
          ["followups", "Follow-ups", "live", 1], ["crm", "CRM", "live", 0.62, "Will you keep my CRM up to date?"],
          ["calls", "Call notes", "live", 1], ["proposals", "Proposals", "live", 0.6], ["renewals", "Renewals", "live", 1]],
    start_work=["batch", "followups", "leads", "sent"],
    A={
        "overview": {"work": "batch",
            "lead": "I find the people who should hear from you, write to them, follow up and keep track of every deal.", "steps": [
            "I build lead lists that match who you sell to, and write each outreach email from your company's brain.",
            "I follow up, keep your CRM up to date, brief you before calls, and draft proposals and renewals.",
            "Our operator checks what matters, and nobody hears from you without your yes."]},
        "icp": {"work": "icp", "lead": "I keep who you sell to, and why they buy, in one place.", "steps": [
            "Onboarding captures your customers: who they are, what hurts, what they say.",
            "Every email is written from that, so it sounds like you know them.",
            "When you learn something on a call, tell me once."]},
        "outreach": {"work": "batch", "lead": "I write your outreach emails, one per person, and send them once you approve.", "steps": [
            "On one onboarding call, our team sets up your sending domain and warms it up, so your emails reach the inbox.",
            "I write each email from your brain and your lead list.",
            "You approve the batch before anything is sent."]},
        "followups": {"work": "followups", "lead": "I follow up, so nobody falls through because you got busy.", "steps": [
            "When someone doesn't reply, I write the next email. It goes out once you've approved it.",
            "When someone does, the reply and what happened go into your brain.",
            "You see who's warm, in Work."]},
        "leads": {"work": "leads", "lead": "I build the list of who to contact.", "steps": [
            "I find companies and people that match who you sell to.",
            "Each name comes with why it fits.",
            "Our operator checks the list before a single email goes out."]},
        "crm": {"work": "crm", "lead": "I keep your CRM up to date, so you don't have to.", "steps": [
            "Every email, reply and call lands where it belongs.",
            "Deals move when something actually happens.",
            "You see where things stand without typing a thing."]},
        "calls": {"work": "calls", "lead": "I brief you before a sales call and write up what was said after.", "steps": [
            "Before: who they are, what they've said, what to ask.",
            "After: the notes and next steps, into your brain.",
            "The next email starts from that."]},
        "proposals": {"work": "proposal", "lead": "I draft the proposal from what you agreed on the call.", "steps": [
            "I write it from your call notes and your prices.",
            "Our operator checks the numbers.",
            "You approve it before it's sent."]},
        "renewals": {"work": "renewals", "lead": "I tell you which customers to talk to before they go quiet.", "steps": [
            "I watch for the ones who've stopped replying or using what they bought.",
            "I draft the note to send.",
            "You decide who gets it."]},
        "approve": approve_ans("Batch 3 of your outreach emails is written: 40 people.", "batch"),
        "myself": {"lead": "Three things, and none of them is typing emails.", "steps": [
            "A 3–5 minute onboarding, once, and one call to set up your sending.",
            "Tell me who you sell to, and approve each batch.",
            "Take the calls and close. That part stays yours."]},
        "checks": checks("our operator", "Nobody hears from you without your yes."),
        "cost": COST,
        "start": {"work": "batch", "lead": "Today. Onboarding takes 3–5 minutes, then one call with our team.", "steps": [
            "Onboarding builds your company's brain.",
            "On one onboarding call, our team sets up your email sending.",
            "Your first batch is drafted for you to approve."]},
        "chatgpt": {"lead": "Every AI tool hands you a plan. I hand you the finished work.", "steps": [
            "ChatGPT writes a cold email, and you still have to send it, follow up and remember who replied.",
            "I write it from your brain, a person on our team checks what matters, you approve, and I send it.",
            "And I already know your company, so you never explain it twice."]},
        "proof": PROOF,
        "sales": {"lead": "Sales is everything above this dot.", "steps": [
            "Each dot is something I run for you: lead lists, outreach, follow-ups, your CRM, call notes, proposals and renewals.",
            "Who you sell to sits under all of them, so every email sounds like you know them.",
            "Touch any of them and I'll tell you exactly what I'd do."]},
        "co": {"lead": "That's your company, the root of everything.", "steps": [
            "Every email starts from what's here, so nobody gets a message that sounds like a stranger wrote it."]},
        "notyet": notyet("I write to the people who should hear from you, and keep every conversation in one place.",
                         "Outreach and follow-ups by email, to lead lists built for who you sell to."),
        "fallback": FALLBACK,
    },
    questions=[["overview", "What exactly will you do?"], ["myself", "What do I still do myself?"],
               ["checks", "Who checks the work?"], ["cost", "What does it cost?"],
               ["chatgpt", "Is this just ChatGPT?"], ["start", "How fast can I start?"], ["proof", "Has anyone used it?"],
               ["outreach", "Outreach emails"], ["followups", "Follow-ups"], ["leads", "Lead lists"]],
    rules=[
        ["notyet", r"/(whats ?app|cold call|calling|dial|\bsms\b|twitter|\bx\b|linked ?in (dm|message|inmail)|\bdms?\b|buy (a )?list|scrap)/i"],
        ["cost", r"/(cost|price|pricing|₹|rupee|\brs\.?\b|pay\b|fee|charge|expensive|how much|bill)/i"],
        ["chatgpt", r"/(chat ?gpt|\bgpt\b|claude|gemini|\bai tool|\bllm\b|copilot)/i"],
        ["icp", r"/(\bicp\b|ideal customer|who (do i|to|should i) sell|persona|segment)/i"],
        ["leads", r"/(\bleads?\b|\blist\b|prospect|who (to|should i) (contact|email))/i"],
        ["followups", r"/(follow ?up|chase|no reply|ghost|repl(y|ies))/i"],
        ["proposals", r"/(proposal|quote|contract)/i"],
        ["renewals", r"/(renew|churn|retention|upsell|existing customer)/i"],
        ["crm", r"/(\bcrm\b|hubspot|salesforce|pipeline|zoho|\bdeals?\b)/i"],
        ["calls", r"/(\bcalls?\b|meeting|\bdemo\b|notes)/i"],
        ["outreach", r"/(cold|outreach|outbound|e-?mail|reach out|send)/i"],
        ["myself", r"/(myself|my part|my job|what do i|do i (still|have|need)|my time)/i"],
        ["checks", r"/(check|review|quality|approv|human|expert|operator|mistake|wrong|control)/i"],
        ["start", r"/(start|onboard|set ?up|how (long|fast|soon)|begin|sign ?up)/i"],
        ["proof", r"/(proof|result|client|customer|used it|work for|case stud|anyone)/i"],
        ["overview", r"/(what (will|would|do|can) you|sales|\bsell|help)/i"],
    ],
    work={
        "batch": {"sec": "needs", "short": "Outreach batch 3",
            "text": "Batch 3 of your outreach emails is written: 40 people from your list. Read one before they go?",
            "draft": "Saw that your team just opened a second office. When that happened to us, the first thing that broke was onboarding. Worth a 15-minute call to compare notes?"},
        "followups": {"sec": "running", "title": "Follow-ups for batch 2: 11 haven't replied", "meta": "agent · each one waits for your yes"},
        "leads": {"sec": "running", "title": "Lead list: 60 companies like your best customer", "meta": "our operator checks it", "kind": "expert"},
        "sent": {"sec": "shipped", "title": "Batch 2 sent: 40 emails, 6 replies so far", "meta": "agent · replies saved to your brain"},
        "icp": {"sec": "shipped", "title": "Who you sell to: set from your onboarding", "meta": "agent · every email follows it"},
        "crm": {"sec": "running", "title": "CRM updated from this week's replies", "meta": "agent"},
        "calls": {"sec": "running", "title": "Brief for tomorrow's call, notes after", "meta": "agent"},
        "proposal": {"sec": "running", "title": "Proposal drafted from Tuesday's call", "meta": "our operator checks the numbers", "kind": "expert"},
        "renewals": {"sec": "running", "title": "2 customers gone quiet: a note for each", "meta": "agent · you decide who gets it"},
        "expert": {"sec": "running", "title": "Batch 3 spot-checked before it reaches you", "meta": "our operator checks it", "kind": "expert"},
    },
),
# ================================================================ OPS (blue)
"ops": dict(
    name="Ops", col="#6f9fd8", expert="our operator", pill="operator",
    status="Keeps the company running",
    intro="Ops, opened up. Ask me exactly what I'd do for yours, or touch any dot.",
    placeholder="Ask what Allya would do for your ops…",
    kids=[["weekly", "Weekly update", "live", 1], ["decisions", "Decisions", "live", 0.62, "What happens when I decide something?"],
          ["investor", "Investor update", "live", 1], ["approve", "Confirm 3 decisions", "you", 0.6],
          ["calendar", "Calendar", "live", 1, "Does it work with my calendar?"], ["money", "Invoices", "live", 0.62],
          ["playbooks", "Playbooks", "live", 1], ["tools", "Tools", "live", 0.6]],
    start_work=["decisions", "investor", "weekly", "saved"],
    A={
        "overview": {"work": "decisions",
            "lead": "I keep the company running: decisions, updates, money and the tools you pay for.", "steps": [
            "Tell me a decision once and it goes into your company's brain, where every agent reads it.",
            "I write your weekly and investor updates, track invoices and spend, keep your playbooks and plan your calendar.",
            "Our operator checks what matters, and nothing goes out without your yes."]},
        "decisions": {"work": "decisions", "lead": "Tell me a decision once, and every agent works from it.", "steps": [
            "Say it in the chat: a new price, a hire, a change of plan.",
            "It goes into your company's brain, with when and why.",
            "Every post, email and draft after that follows it."]},
        "calendar": {"work": "calendar", "lead": "I plan your week from your Google Calendar.", "steps": [
            "Connect it once, after onboarding.",
            "I plan the week from it, and book or move meetings for you.",
            "Nothing goes on your calendar without your yes."]},
        "weekly": {"work": "weekly", "lead": "I write the weekly update from what actually happened.", "steps": [
            "What shipped, what's stuck, what's next, from your brain.",
            "You fix what's wrong and approve it.",
            "So nobody writes it from memory."]},
        "investor": {"work": "investor", "lead": "I draft your investor update every month, from real numbers.", "steps": [
            "What happened, the numbers you track, and what you need help with.",
            "Our operator checks the numbers before you see it.",
            "You approve it before it's sent."]},
        "money": {"work": "invoices", "lead": "I keep track of what's owed to you, and what you owe.", "steps": [
            "Invoices out, and a reminder when one is late.",
            "Spend that's creeping up, flagged.",
            "Not a rupee moves without your OK."]},
        "playbooks": {"work": "playbooks", "lead": "I write down how your company does things, so you stop explaining it.", "steps": [
            "From your brain: how you onboard a customer, run a launch, handle a refund.",
            "Kept up to date when something changes.",
            "So anyone new can follow it without asking you."]},
        "tools": {"work": "tools", "lead": "I keep track of the tools you pay for.", "steps": [
            "What you pay for, and what renews when.",
            "What nobody uses any more, flagged.",
            "You decide what goes."]},
        "approve": {"tag": "you", "work": "decisions", "lead": "This is what “waiting on you” looks like.", "steps": [
            "Three decisions from this week's chats are written into your brain.",
            "Check they're right. Everything I write after this follows them.",
            "They're at the top of Work. Open them and read them."]},
        "myself": {"lead": "Three things, and none of them is admin.", "steps": [
            "A 3–5 minute onboarding, once.",
            "Tell me when something's decided, and approve what I draft.",
            "Make the calls only a founder can make."]},
        "checks": checks("our operator", "Nothing goes out, and not a rupee moves, without your yes."),
        "cost": COST,
        "start": {"work": "decisions", "lead": "Today. Onboarding takes 3–5 minutes.", "steps": [
            "Onboarding builds your company's brain.",
            "Connect Google Calendar right after.",
            "Tell me your first decision, and every agent works from it."]},
        "chatgpt": {"lead": "Every AI tool hands you a plan. I hand you the finished work.", "steps": [
            "ChatGPT drafts an investor update, and you still have to find the numbers, check them and send it.",
            "I write it from your brain, our operator checks the numbers, you approve, and it goes out.",
            "And I already know your company, so you never explain it twice."]},
        "proof": {"lead": "Yes. One ops client had 28 tasks done in their first 30 days.", "steps": [
            "A marketing client launched 13 campaigns in their first month.",
            "About 85% of the work is agents and 15% our operators, and we show you that split."]},
        "ops": {"lead": "Ops is everything above this dot.", "steps": [
            "Each dot is something I run for you: decisions, your calendar, the weekly and investor updates, invoices, playbooks and tools.",
            "Your company's brain sits under all of them, so nothing is explained twice.",
            "Touch any of them and I'll tell you exactly what I'd do."]},
        "co": {"lead": "That's your company, the root of everything.", "steps": [
            "Every update and playbook starts from what's here, so nothing has to be explained twice."]},
        "notyet": notyet("I keep the company running around your accountant and lawyer, not instead of them.",
                         "Decisions, updates, invoices and spend, playbooks and the tools you pay for.",
                         "Your tax, legal and compliance stay with the people you trust for them."),
        "fallback": FALLBACK,
    },
    questions=[["overview", "What exactly will you do?"], ["myself", "What do I still do myself?"],
               ["checks", "Who checks the work?"], ["cost", "What does it cost?"],
               ["proof", "Has anyone used it?"], ["chatgpt", "Is this just ChatGPT?"], ["start", "How fast can I start?"],
               ["investor", "Investor update"], ["decisions", "Decisions"], ["calendar", "Calendar"]],
    rules=[
        ["notyet", r"/(payroll|\btax|\bgst\b|accounting|bookkeep|legal|compliance|\bbank)/i"],
        ["cost", r"/(cost|price|pricing|₹|rupee|\brs\.?\b|pay\b|fee|charge|expensive|how much|bill)/i"],
        ["chatgpt", r"/(chat ?gpt|\bgpt\b|claude|gemini|\bai tool|\bllm\b|copilot)/i"],
        ["investor", r"/(investor|\bboard\b|\bvcs?\b|fundrais)/i"],
        ["weekly", r"/(weekly|team update|standup|status update|report)/i"],
        ["calendar", r"/(calendar|meeting|schedul|\bbook)/i"],
        ["money", r"/(invoice|spend|expense|money|cash|payment)/i"],
        ["playbooks", r"/(playbook|process|\bsops?\b|how we do|document)/i"],
        ["tools", r"/(\btools?\b|software|subscription|saas|renew)/i"],
        ["decisions", r"/(decision|decide|remember|memory|brain)/i"],
        ["myself", r"/(myself|my part|my job|what do i|do i (still|have|need)|my time)/i"],
        ["checks", r"/(check|review|quality|approv|human|expert|operator|mistake|wrong|control)/i"],
        ["start", r"/(start|onboard|set ?up|how (long|fast|soon)|begin|sign ?up)/i"],
        ["proof", r"/(proof|result|client|customer|used it|work for|case stud|anyone)/i"],
        ["overview", r"/(what (will|would|do|can) you|\bops\b|operations|admin|help)/i"],
    ],
    work={
        "decisions": {"sec": "needs", "short": "3 decisions", "after": "agent · saved to your brain",
            "text": "Three decisions from this week's chats are written into your brain. Check they're right?",
            "draft": "1. Annual plans get two months free, from 1 January.  2. The sales hire waits until March.  3. Fridays stay free of calls."},
        "investor": {"sec": "running", "title": "December investor update", "meta": "our operator checks the numbers", "kind": "expert"},
        "weekly": {"sec": "running", "title": "Weekly update: what shipped, what's stuck", "meta": "agent · from your brain"},
        "saved": {"sec": "shipped", "title": "New pricing decision saved to your brain", "meta": "agent · every draft now follows it"},
        "calendar": {"sec": "shipped", "title": "Google Calendar connected", "meta": "agent · connected after onboarding"},
        "invoices": {"sec": "running", "title": "2 invoices overdue: reminders drafted", "meta": "agent · you approve before they go"},
        "playbooks": {"sec": "running", "title": "Playbook: how you onboard a customer", "meta": "agent · from your brain"},
        "tools": {"sec": "running", "title": "3 tools renew this month, 1 unused", "meta": "agent · you decide"},
        "expert": {"sec": "running", "title": "Numbers for the investor update", "meta": "our operator checks them before you see them", "kind": "expert"},
    },
),
}

# ---------------------------------------------------------------- colour helpers
def rgb(hex_):
    h = hex_.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def mix(hex_, t, to=(255, 255, 255)):
    return "#" + "".join(f"{round(c + (o - c) * t):02x}" for c, o in zip(rgb(hex_), to))
def lum(hex_):
    def ch(c):
        c /= 255; return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb(hex_)); return 0.2126 * r + 0.7152 * g + 0.0722 * b


# what each page tells search engines and link previews: what Allya does there, no status labels
DESC = {
    "hiring": "Allya runs your hiring: the post, the job description, screening, interviews, offers and a new hire's first week. Nothing goes out without your yes.",
    "pr": "Allya gets your company talked about: founder posts, announcements, pitches to reporters and a press kit. Nothing goes out without your yes.",
    "sales": "Allya runs your sales: lead lists, outreach and follow-ups, your CRM, call notes, proposals and renewals. Nobody hears from you without your yes.",
    "ops": "Allya keeps your company running: decisions in one place, weekly and investor updates, invoices, playbooks and your tools. Nothing goes out without your yes.",
}

# search-shaped titles from seo/07 (copy/pr.md, copy/ops.md); the rest use the shared pattern
TITLE = {
    "pr": "Startup PR without an agency retainer · Allya",
    "ops": "Startup ops: updates, invoices and decisions · Allya",
}

def sub(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        sys.exit(f"template changed: expected {count}× {old[:60]!r}, found {n}")
    return s.replace(old, new)


def js(v):
    return json.dumps(v, ensure_ascii=False)


def build(key, d):
    s = TPL
    col = d["col"]; r, g, b = rgb(col)
    ink = mix(col, 0.42); hov = mix(col, 0.14)
    on = "#0a0a0a" if lum(col) > 0.25 else "#fff"  # light department colours take dark type on buttons
    name = d["name"]; low = name.lower() if key != "pr" else "PR"

    # ---- colour: clay → the department's own, everywhere (one colour per department)
    s = sub(s, "185, 106, 74", f"{r}, {g}, {b}", s.count("185, 106, 74"))
    s = sub(s, "--clay: #b96a4a; --clay-ink: #e0a283;", f"--clay: {col}; --clay-ink: {ink}; --on-clay: {on};")
    s = sub(s, "#c97a59", hov, 2)
    s = sub(s, "--human-bg: #2a2113; --human-border: #453619; --human-ink: #e7c98a;",
            f"--human-bg: {mix(col, 0.82, (10, 10, 10))}; --human-border: {mix(col, 0.62, (10, 10, 10))}; --human-ink: {ink};")
    s = sub(s, "background: var(--clay); color: #fff; display: grid;", "background: var(--clay); color: var(--on-clay); display: grid;")
    s = sub(s, "background: var(--clay); color: #fff; font-size: 14px;", "background: var(--clay); color: var(--on-clay); font-size: 14px;")
    s = sub(s, 'const CLAY = "#B96A4A"', f'const CLAY = "{col}"')

    # ---- words in the page
    ttl = TITLE.get(key, f"{name} for early-stage startups, run by Allya")
    s = sub(s, "<title>Marketing for early-stage startups, run by Allya</title>", f"<title>{ttl}</title>")
    s = sub(s, 'content="Marketing for early-stage startups, run by Allya"', f'content="{ttl}"')
    s = sub(s, "Allya runs your marketing: LinkedIn, email, ads, launches and search, planned, written and published once you say yes.",
            DESC[key], 2)  # the page description and its share card say what Allya does there
    s = sub(s, "/* The product's own Marketing floor (product-next /marketing): same tokens, same clay.",
            f"/* Built from marketing.html by tools/make_depts.py: the same floor, in {name}'s colour.")
    s = sub(s, "<b>Marketing</b>", f"<b>{name}</b>")
    s = sub(s, "Plans, writes and publishes your marketing", d["status"])
    s = sub(s, "Marketing, opened up. Ask me exactly what I'd do for yours, or touch any dot.", d["intro"])
    s = sub(s, "The brain · marketing", f"The brain · {low}")
    s = sub(s, "Marketing's branch of your company brain.", f"{name}'s branch of your company brain.")
    s = sub(s, "Ask what Allya would do for your marketing…", d["placeholder"])
    s = sub(s, "Ask Allya about your marketing", f"Ask Allya about your {low}")

    # ---- what Allya says, the chips, the rules, the work
    a0 = s.index("  // Written from Content/allya-messaging.md (the canon)"); a1 = s.index("  const shown = new Set();")
    rules = ",\n".join(f'    ["{k}", {re_}]' for k, re_ in d["rules"])
    block = (
        f"  // {name}: written from Content/allya-messaging.md. The website sells the vision: no status labels.\n"
        f"  const A = {js(d['A'])};\n"
        '  const TAG = { you: "Waiting on you" };\n\n'
        "  // what a visitor can tap, in order; asked ones drop away\n"
        f"  const QUESTIONS = {js(d['questions'])};\n"
        "  // typed questions: the first rule that matches wins\n"
        f"  const RULES = [\n{rules},\n  ];\n\n"
        "  // ---------------- the work it runs (an example) ----------------\n"
        f"  const WORK = {js(d['work'])};\n"
    )
    s = s[:a0] + block + s[a1:]
    s = sub(s, 'kind === "expert" ? "operator" : "agent"', f'kind === "expert" ? {js(d["pill"])} : "agent"')
    s = sub(s, 'const r = row("spin", `${w.short}: approved`, "agent · goes out on schedule");',
            'const r = row("spin", `${w.short}: approved`, w.after || "agent · goes out on schedule");')
    s = sub(s, '["post", "campaign", "operator", "published"].reverse()', f'{js(d["start_work"])}.reverse()')

    # ---- the branch
    k0 = s.index("  const KIDS = ["); k1 = s.index("  const nodes = [")
    s = s[:k0] + f"  const KIDS = {js(d['kids'])}; // [id, label, live|you, reach, question?]\n" + s[k1:]
    s = sub(s, '...KIDS.map(([id, label, st, d], i) => ({ id, label, st, d, i, tier: 2 })),',
            '...KIDS.map(([id, label, st, d, q], i) => ({ id, label, st, d, q, i, tier: 2 })),')
    s = sub(s, '{ id: "marketing", label: "Marketing", tier: 1, st: "live" }', f'{{ id: "{key}", label: "{name}", tier: 1, st: "live" }}')
    s = sub(s, "byId.marketing", f"byId.{key}", 2)
    s = sub(s, "(n.st === \"you\" ? \"“Approve Tuesday’s post”: what's that?\" : `What would you do for ${n.label}?`)",
            "(n.q || (n.st === \"you\" ? `“${n.label}”: what's that?` : `What would you do for ${n.label}?`))")
    s = sub(s, ': "What\'s in Marketing?";', f': "What\'s in {name}?";')
    s = sub(s, "window.__mkt = {", "window.__mkt = window.__dept = {")
    # for the checks: every name's box on the brain card, so a test can prove none overlap or spill
    s = sub(s, "nodes: () => nodes.map((n) => ({ id: n.id, x: n.x, y: n.y })) };",
            "nodes: () => nodes.map((n) => ({ id: n.id, x: n.x, y: n.y })), labels: () => nodes.map((n) => { ctx.font = fontOf(n); const w = ctx.measureText(n.label).width, fs = n.tier === 2 ? 12.5 : 13.5, x = n.hx + n.lx, y = n.hy + n.ly; return { id: n.id, l: x - w / 2, r: x + w / 2, t: y, b: y + fs, cw: CW, ch: CH }; }) };")
    s = sub(s, "// ---------------- marketing's branch of the brain ----------------", f"// ---------------- {low}'s branch of the brain ----------------")
    s = sub(s, "One colour for the whole department (clay).", f"One colour for the whole department ({col}).")

    # ---- the sections under the app: this department's, in place of marketing's
    s = DS.swap(s, key)

    # sanity: nothing of marketing's words should survive
    for bad in ["Meta ads", "Tuesday", "13 campaigns in their first month.\"]", "cofounder", "fractional", "$", "WhatsApp"]:
        if bad == "$":
            if re.search(r"\$\d", s): sys.exit(f"{key}: dollar price")
            continue
        if bad == "WhatsApp" and "WhatsApp" in block: sys.exit(f"{key}: says WhatsApp")
        if bad in ("cofounder", "fractional") and bad in s.lower(): sys.exit(f"{key}: banned word {bad}")
    if "Meta ads" in s and key != "marketing": print(f"note: {key} still mentions Meta ads")
    for bad in ["on the way", "On the way", "live today", "Live now", "Not today", "roadmap"]:
        if bad in block: sys.exit(f"{key}: still says {bad!r}")
    for kid in d["kids"]:
        assert kid[0] in d["A"], f"{key}: no answer for dot {kid[0]}"
    for a in d["A"].values():
        if a.get("work"): assert a["work"] in d["work"], f"{key}: no work item {a['work']}"
    for q, _ in d["questions"]: assert q in d["A"], q
    for k, _ in d["rules"]: assert k in d["A"], k
    for w in d["start_work"]: assert w in d["work"], w
    (BASE / f"{key}.html").write_text(s, encoding="utf-8", newline="\n")
    print(f"{key}.html  {len(s):,} bytes  colour {col} (button type {on})")


if __name__ == "__main__":
    for k, d in DEPTS.items():
        build(k, d)
