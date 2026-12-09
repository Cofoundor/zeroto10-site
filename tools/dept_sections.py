"""The content under each department page's chat (9 Dec 2026, the founder: "there is very little
content, add much more content… complete all the pages"; the outline was approved with "Yes, write
them").

tools/make_depts.py renders this into marketing.html, hiring.html, pr.html, sales.html and ops.html,
between the "dept sections" markers. Edit the words here, then run:

    python -I -X utf8 tools/make_depts.py

The rules are the canon's (Content/allya-messaging.md): the site sells the vision, so everything is
in the present tense with no "live" / "on the way" / "roadmap" labels; proof only from the proof
bank (13 campaigns, 28 tasks, 85/15); ₹1,000 a month for initial customers plus a price per job,
never a per-job price and never the first-50 detail; no invented people (the humans are "our
operator", "your hiring expert", "your PR expert"); no WhatsApp; no client names; no promise nobody
can keep (press coverage). Example work is labelled as example work and names nobody.

Each department has, in order:
  peek    the band at the bottom of the first screen
  jobs    01: eight jobs, each [title, what Allya does, what you get, (label, what's yours)]
  run     02: one job start to finish, five steps [who, title, text, what you'd say (optional)]
          who is "you" (red), "allya" (lime) or "check" (a person, white)
  docs    03: three pieces of example work
  check   04: who checks what
  part    05: what Allya does / what you decide
  faq     06: questions people ask
  price   07: what a job is, in this department
"""

ALLYA_CHATGPT = "ChatGPT hands you a draft, and you still have to {rest}. Allya finishes the job: it writes from your company’s brain, a person on our team checks what matters, you approve, and it’s done. You never explain your company twice."

CONTENT = {
# ===================================================================== MARKETING (clay)
"marketing": dict(
    noun="marketing",
    jobs_h=("Your marketing, ", "planned, written and published", "."),
    intro_q='What does Allya do for marketing?',
    intro_a='It plans the week from what’s happening at your company, writes the LinkedIn posts, emails and ads from one brain so they all say the same thing, has our operator check what has to be right, and publishes only what you approve. For one marketing client, that meant 13 campaigns launched in month one.',
    jobs_sub="Eight jobs, all run from the same brain, so every post, email and ad says the same thing about you.",
    jobs=[
        ["LinkedIn posts", "Planned each week from what’s happening at your company, written in your voice, published on the day you approve.",
         "A week of posts, each with its day and time.", ("You approve", "Every post, before it goes out.")],
        ["Email", "Newsletters, launch notes and follow-ups, written from what actually happened, sent to the people who should get them.",
         "Emails from your own domain, warmed up so they reach the inbox.", ("You approve", "Each email, before it’s sent.")],
        ["Meta ads", "Ads written from your positioning, so they say what your posts and emails say, run inside a budget you set.",
         "Ads ready to run, with the audience and the cap.", ("You approve", "The budget cap and each ad.")],
        ["Google ads", "Search ads for what your buyers already look for, built the same way as your Meta ads.",
         "Ads and the searches they answer.", ("You approve", "The cap and each ad.")],
        ["Launches", "The post, the email and the ads for a launch, ready to go out together on the day.",
         "A launch that runs from one checklist.", ("You approve", "Each piece, once.")],
        ["Search and your site", "The questions your buyers search before they find you, answered on your website.",
         "Drafted changes for the pages that matter.", ("You approve", "Every change, before it’s made.")],
        ["Community", "The groups and threads your buyers are already in, and what’s worth saying there.",
         "Replies and posts that add something, not pitches.", ("You do", "Post them yourself, in your own name.")],
        ["Positioning and ideas", "One clear story about who you’re for, and a steady list of things worth saying.",
         "Post ideas from your launches, wins and customers’ words.", ("You pick", "Which ideas become posts.")],
    ],
    run_h=("One launch, ", "from a line to live", "."),
    run_sub="This is how a single job runs. Every job in marketing follows the same five steps.",
    run=[
        ["you", "You say it in a line", "Tell Allya the way you’d tell a colleague.", "We launch the new plan on the 15th."],
        ["allya", "Allya drafts from your brain", "A LinkedIn post, a launch email and two Meta ads, each written from your positioning and what you’ve already said about the plan."],
        ["check", "Our operator checks it", "The claims, the numbers, the dates and the tone, before any of it reaches you."],
        ["you", "You approve", "Read each piece, change anything by saying so, then approve. Nothing goes out without your yes."],
        ["allya", "It goes live, and it learns", "Everything goes out on the 15th. What people did with it goes back into your brain, so the next launch starts smarter."],
    ],
    docs_h=("Finished work, ", "not a plan", "."),
    docs_sub="Three pieces from a launch week. This is example work, written the way Allya writes yours.",
    docs=[
        dict(title="LinkedIn post", right="Tue 9:00", text=[
            "Last week we shipped the thing our first customers kept asking for. It took us three tries.",
            "The first two solved the problem we thought they had. The third solved the one they described, in their own words, on calls we almost didn’t take.",
            "If you’re building something, the fastest research you can do is to read your own call notes again."],
            foot=("you", "Written from your launch notes · waiting for your yes")),
        dict(title="Launch email", right="1,240 people", subject="The new plan is live, and it’s built on what you told us", text=[
            "You asked for one thing more than anything else: to stop setting the same thing up twice.",
            "From today, the new plan does it once and keeps it. Here’s what changes for you, and what doesn’t."],
            foot=("you", "From your own domain · sent once you approve")),
        dict(title="Meta ad", right="Inside your cap", sections=[
            ["Headline", "Set it up once."],
            ["Main text", "Stop doing the same setup twice. The new plan remembers how your team works."],
            ["Audience", "Founders and operations leads at companies like your best customers."]],
            foot=("you", "Runs only inside the budget cap you set · waiting for your yes")),
    ],
    expert="our operator",
    check_sub="About 85% of the work is done by agents. The precision-critical 15% is checked by our operator, one of our own people, before it reaches you.",
    check=[
        ["does", "Agents", "Plan the week, write every draft, schedule it, and publish what you approve."],
        ["check", "Our operator", "Reads what has to be right: claims you’d have to stand behind, numbers, dates, anything that mentions a customer."],
        ["you", "You", "Approve, edit or drop each piece. Nothing reaches a customer without your yes."],
    ],
    part_does=["Plans the week from what’s happening at your company", "Writes every post, email and ad",
               "Schedules and publishes what you approve", "Sets up your sending and ad accounts with you, once",
               "Tracks what worked and feeds it back into your brain", "Keeps every channel saying the same thing"],
    part_you=["What your company stands for", "The ad budget, and when to stop it",
              "Every post, email and ad, before it goes", "Anything that changes the story"],
    faq=[
        ["Will it sound like me?", "It writes from your company’s brain, which starts with a 3–5 minute onboarding and grows with every post you approve or change. Tell Allya what’s off in plain words, and every draft after that follows it."],
        ["What do I need to set up?", "Onboarding takes 3–5 minutes, and LinkedIn connects right after. Your email sending and your ad accounts are set up with our team on one onboarding call."],
        ["Can it spend money without me?", "No. You set a budget cap for ads, and every ad waits for your OK. Not a rupee moves without it."],
        ["What if I don’t like a draft?", "Say what to change, and Allya rewrites it. Or drop it. Nothing goes out until you approve it."],
        ["Which channels does it cover?", "LinkedIn, email, Meta and Google ads, your website and search, and the communities your buyers are in, all planned from one brain."],
        ["Is this just ChatGPT?", ALLYA_CHATGPT.format(rest="post it, send it and keep track of it")],
        ["Should I hire an agency instead?", "Sometimes, yes: an agency brings a team of specialists and ad budgets at scale. If you need finished marketing every week without a retainer, Allya is built for that. The full comparison is on the Allya or a marketing agency page, linked at the foot of this page."],
    ],
    price="Every post, email or ad set is a job: it shows its price and waits for your yes before it runs.",
),
# ===================================================================== SALES (teal)
"sales": dict(
    noun="sales",
    jobs_h=("Your sales, ", "from list to signed", "."),
    intro_q='What does Allya do for sales?',
    intro_a='It finds people who match your buyers and says why each fits, writes one email per person from your company’s brain, sends from your own domain once you approve the batch, follows up, and logs every reply. Our operator checks the list before anyone is contacted. The calls and the close stay yours.',
    jobs_sub="Eight jobs that keep your pipeline moving, all from the same brain, so every email sounds like you know the person.",
    jobs=[
        ["Who you sell to", "Your buyers in one place: who they are, what hurts, and the words they use for it.",
         "A buyer profile every email follows.", ("You approve", "What goes in it.")],
        ["Lead lists", "Companies and people that match your buyers, each with a line on why it fits.",
         "A checked list, ready for outreach.", ("You approve", "The list, before anyone is contacted.")],
        ["Outreach emails", "One email per person, written from your brain and what’s happening at their company.",
         "Batches ready to send from your own domain.", ("You approve", "Each batch.")],
        ["Follow-ups", "The next email when someone goes quiet, so nobody falls through because you got busy.",
         "Follow-ups written and timed.", ("You approve", "Each one, before it goes.")],
        ["Your CRM", "Every email, reply and call logged where it belongs, and deals moved when something actually happens.",
         "A pipeline that’s current without you typing a thing.", ("You decide", "When a deal is won or lost.")],
        ["Call briefs and notes", "A short brief before each sales call, and the notes and next steps after it.",
         "One page before the call, one after.", ("You approve", "The next steps.")],
        ["Proposals", "Drafted from what you agreed on the call, with your prices and terms.",
         "A proposal with every number checked.", ("You approve", "It, before it’s sent.")],
        ["Renewals", "Customers who’ve gone quiet or stopped using what they bought, flagged before they leave.",
         "A note drafted for each one.", ("You decide", "Who gets one.")],
    ],
    run_h=("One batch, ", "from a list to replies", "."),
    run_sub="This is how a single job runs. Every job in sales follows the same five steps.",
    run=[
        ["you", "You say who", "Describe your buyer the way you’d describe them to a new salesperson.", "Heads of operations at logistics companies in India."],
        ["allya", "Allya builds the list and writes", "Sixty companies that match, each with why, and one email per person, written from your brain."],
        ["check", "Our operator checks it", "The list, the facts in every email, and that nothing promises what you can’t deliver."],
        ["you", "You approve the batch", "Read a few, change the angle if you like, and approve. Nothing is sent without your yes."],
        ["allya", "It sends, follows up and learns", "Replies land in your CRM, follow-ups wait for your yes, and what worked goes back into your brain for the next batch."],
    ],
    docs_h=("Emails that sound like you ", "know them", "."),
    docs_sub="One email, its follow-up and the list behind them. This is example work, written the way Allya writes yours.",
    docs=[
        dict(title="Outreach email", right="14 of 40", subject="Onboarding after a second office", text=[
            "Saw that your team just opened a second office. When that happened to us, the first thing that broke was onboarding: the same questions, answered twice, by the people with the least time.",
            "We fixed it by writing it down once. Worth 15 minutes to compare notes?"],
            foot=("you", "From your own domain · part of batch 3 · waiting for your yes")),
        dict(title="Follow-up", right="4 days later", subject="Re: Onboarding after a second office", text=[
            "One more thought on onboarding, then I’ll leave it: the fix took us an afternoon, not a project.",
            "Happy to send the one-page version if that’s easier than a call."],
            foot=("you", "Goes out only if there’s no reply · waiting for your yes")),
        dict(title="Lead list", right="60 companies", rows=[
            ["Logistics company, Pune", "Opened a second warehouse this year · fits: a growing operations team"],
            ["Freight forwarder, Mumbai", "Hiring four operations roles · fits: onboarding load"],
            ["Cold-chain company, Bengaluru", "New head of operations · fits: a new owner, open to change"]],
            foot=("check", "Checked by our operator · nobody contacted yet")),
    ],
    expert="our operator",
    check_sub="About 85% of the work is done by agents. The precision-critical 15% is checked by our operator, one of our own people, before it reaches you.",
    check=[
        ["does", "Agents", "Build the lists, write every email, send what you approve, follow up and log it all."],
        ["check", "Our operator", "Checks the list before a single email goes out, the facts in each email, and the numbers in every proposal."],
        ["you", "You", "Approve each batch, take the calls and close. Nobody hears from you without your yes."],
    ],
    part_does=["Finds people who match your buyers", "Writes one email per person",
               "Follows up when someone goes quiet", "Keeps your CRM current",
               "Briefs you before calls and writes up after", "Drafts proposals and renewal notes"],
    part_you=["Who you sell to", "Every batch, before it’s sent", "The calls, the price and the close", "Which customers get a renewal note"],
    faq=[
        ["Will my emails land in spam?", "Our team sets up your sending domain on one onboarding call and warms it up before the first batch, so your emails reach the inbox."],
        ["Where do the leads come from?", "Allya finds companies and people that match who you sell to, and says why each one fits. Our operator checks the list before anyone is contacted."],
        ["Whose name is on the emails?", "Yours. They go out from your own domain, and replies come straight to you and into your CRM."],
        ["Will it work with my CRM?", "Every email, reply and call is logged where it belongs, so your pipeline stays current. Tell us which CRM you use on your onboarding call."],
        ["Who takes the sales calls?", "You do. Allya briefs you before each call and writes up the notes and next steps after it, so the next email starts from what was said."],
        ["Is this just ChatGPT?", ALLYA_CHATGPT.format(rest="send it, follow up and remember who replied")],
    ],
    price="Every batch of emails is a job: it shows its price and waits for your yes before anything is sent.",
),
# ===================================================================== HIRING (gold)
"hiring": dict(
    noun="hiring",
    jobs_h=("Your hiring, ", "from the first post to the first week", "."),
    intro_q='What does Allya do for hiring?',
    intro_a='It writes the job description from what the role really needs, posts it in your name once you approve, reads every application against it, and gives you a shortlist with the reason for each name. Your hiring expert checks the shortlist and the offer letter before you see them. Who you hire is always your call.',
    jobs_sub="Eight jobs, all from the same brain, so the people you want hear the same story your customers do.",
    jobs=[
        ["Hiring post", "Written from your brain, what you’re building and who you need, and published on LinkedIn when you say yes.",
         "A post that sounds like your other posts.", ("You approve", "The post.")],
        ["Job descriptions", "The work, the first 90 days and what good looks like, from a one-line brief.",
         "A description your hiring expert has checked.", ("You approve", "It, before it goes anywhere.")],
        ["Why join", "Why anyone should join you, in words you’ve already approved.",
         "One story every post and description follows.", ("You approve", "The story.")],
        ["Sourcing", "People whose work matches the role, each with a line on why.",
         "A list of people worth talking to.", ("You decide", "Who gets a message.")],
        ["Screening", "Every application read against what you said the role needs.",
         "A short list, with the reason for each name.", ("You decide", "Who you meet.")],
        ["Interviews", "Booked on your Google Calendar, with a short brief before each one.",
         "Times that work, and a note on each person.", ("You approve", "The times.")],
        ["Offers", "Drafted from what you’ve agreed with the person, checked by your hiring expert.",
         "An offer letter ready to send.", ("You approve", "Every word of it.")],
        ["First week", "A new hire’s first week, planned before they arrive.",
         "Where things live, who to ask, what’s already decided.", ("You approve", "The plan.")],
    ],
    run_h=("One role, ", "from a line to a shortlist", "."),
    run_sub="This is how a single job runs. Every job in hiring follows the same five steps.",
    run=[
        ["you", "You say the role in a line", "Tell Allya who you need the way you’d tell a friend.", "We need a sales lead who has sold to clinics."],
        ["allya", "Allya drafts", "The job description and the hiring post, from your brain: what you’re building, why it matters and who you need."],
        ["check", "Your hiring expert checks it", "The description, the must-haves, and anything that could put the right people off."],
        ["you", "You approve", "Change anything by saying so. It’s published on LinkedIn, in your name, when you say yes."],
        ["allya", "It reads, sorts and books", "Every application is read, a shortlist comes with reasons, and interviews land on your calendar once you pick."],
    ],
    docs_h=("Hiring work, ", "done properly", "."),
    docs_sub="A job description, the post that goes with it, and the shortlist that comes back. This is example work, written the way Allya writes yours.",
    docs=[
        dict(title="Job description", right="Sales lead", sections=[
            ["What you’ll do", "Own our sales to clinics, from the first call to the signed contract."],
            ["Your first 90 days", "Close your first five clinics, and write down how you did it."],
            ["You’ll do well here if", "You’ve sold to clinics before, and you like being the first person in a role."]],
            foot=("check", "Checked by your hiring expert · waiting for your yes")),
        dict(title="Hiring post", right="LinkedIn", text=[
            "We’re hiring our first sales lead.",
            "Clinics tell us the same thing every week: they lose patients to empty slots they can’t see coming. We’ve built the fix. Now we need someone who has sold to clinics and wants to build the way we sell.",
            "If that’s you, or someone you know, reply here."],
            foot=("you", "In your name · waiting for your yes")),
        dict(title="Shortlist", right="12 read", rows=[
            ["Applicant 1", "Six years selling software to hospitals · strong fit: the same buyer"],
            ["Applicant 2", "First sales hire at two startups · fit: has built from zero"],
            ["Applicant 3", "Clinic operations, no sales role yet · maybe: knows the buyer"]],
            foot=("check", "Checked by your hiring expert · you pick who to meet")),
    ],
    expert="your hiring expert",
    check_sub="About 85% of the work is done by agents. The precision-critical 15% is checked by your hiring expert, one of our own people, before it reaches you.",
    check=[
        ["does", "Agents", "Write the post and the description, find people, read every application and book the interviews."],
        ["check", "Your hiring expert", "Checks the job description, the shortlist and the offer letter before you see them."],
        ["you", "You", "Meet the people and make the call. Nobody is contacted, and nothing is sent, without your yes."],
    ],
    part_does=["Writes the hiring post and the job description", "Finds people worth talking to",
               "Reads every application", "Books the interviews and briefs you",
               "Drafts the offer letter", "Gets the first week ready"],
    part_you=["Who you need, in a line", "Who gets contacted", "Who you hire, and the offer", "What the first week is for"],
    faq=[
        ["Where does it post the job?", "On LinkedIn, in your name, once you approve it. Tell us on your onboarding call where else the people you want are looking."],
        ["Does it contact people on its own?", "No. Allya finds people and says why each one fits. Nobody gets a message until you approve it."],
        ["Who reads the applications?", "Allya reads every one against what you said the role needs, and your hiring expert checks the shortlist before you see it."],
        ["Does it decide who gets hired?", "No. It writes, sorts, books and drafts. Who you hire is your call, every time."],
        ["Can it handle the offer?", "It drafts the offer letter from what you’ve agreed with the person. Your hiring expert checks it, and nothing is sent without your yes."],
        ["Is this just ChatGPT?", ALLYA_CHATGPT.format(rest="publish it, share it and keep track of who replied")],
    ],
    price="Every post, job description or shortlist is a job: it shows its price and waits for your yes before it runs.",
),
# ===================================================================== PR (violet)
"pr": dict(
    noun="PR",
    jobs_h=("Your PR, ", "from story to reporter", "."),
    intro_q='Can an early-stage startup do PR without an agency?',
    intro_a='Yes, if someone does the work: finds the story in what you actually shipped, picks the reporters who cover it, writes a pitch for each, and follows up. Allya does that from your company’s brain, your PR expert checks every pitch, and it goes out in your name once you approve. It never pays for placement, and nobody can honestly guarantee coverage.',
    jobs_sub="Eight jobs that earn you attention, all from the same brain, so reporters hear the same story your customers do.",
    jobs=[
        ["Founder posts", "Posts in your name about what you’ve learned: a decision, a mistake, a number you’re proud of.",
         "A post a week, in your voice.", ("You approve", "Every post.")],
        ["Announcements", "A launch, a new customer, a new hire: written up with the facts right, and posted.",
         "The announcement, ready to go out.", ("You approve", "It, before it goes.")],
        ["Story angles", "The stories in your company a reporter would actually want, and why they matter now.",
         "Angles to pick from, every month.", ("You pick", "Which ones to pitch.")],
        ["Media list", "The reporters who cover your space, and what each of them wrote last.",
         "A list your PR expert has checked.", ("You decide", "Who gets contacted.")],
        ["Pitches", "A short pitch for each reporter, written from what they cover, not one email for all of them.",
         "Pitches ready to send.", ("You approve", "Each pitch.")],
        ["Coverage", "Every mention in one place, and what it brought in.",
         "A record the next pitch learns from.", ("You decide", "What’s worth sharing.")],
        ["Press kit", "Your story, the facts and the numbers you’re happy to share, kept current.",
         "A press kit that changes when you do.", ("You approve", "What’s in it.")],
        ["Your story", "Why your company matters, in one place every post and pitch starts from.",
         "One story, told the same way everywhere.", ("You approve", "The story.")],
    ],
    run_h=("One announcement, ", "from a line to the press", "."),
    run_sub="This is how a single job runs. Every job in PR follows the same five steps.",
    run=[
        ["you", "You say what happened", "One line is enough.", "We just signed our biggest customer yet."],
        ["allya", "Allya drafts", "The announcement, a founder post on what it taught you, and an angle for the reporters who cover your market."],
        ["check", "Your PR expert checks it", "The facts, what you can and can’t say about the customer, and every pitch before it reaches you."],
        ["you", "You approve", "Each piece, in your name. Nothing goes out without your yes."],
        ["allya", "It goes out, and it learns", "The posts publish, the pitches go to the right reporters, and any coverage is logged with what it brought in."],
    ],
    docs_h=("Attention you ", "earn", "."),
    docs_sub="A founder post, a pitch and the angles behind them. This is example work, written the way Allya writes yours.",
    docs=[
        dict(title="Founder post", right="Thu 8:30", text=[
            "We almost shipped the feature everyone asked for. We didn’t.",
            "Before building it, we asked our ten most active customers one question: what would you stop doing if this existed? Seven said nothing. The three who had an answer all described the same problem, and it wasn’t the feature.",
            "We built that instead."],
            foot=("you", "In your name · written from a decision you made last week · waiting for your yes")),
        dict(title="Pitch", right="Health tech", subject="Clinics lose patients to slots they can see coming", text=[
            "You wrote last month about clinics struggling to fill appointments. We’ve been working on exactly that, and one finding surprised us: most empty slots are known about two days ahead, and nobody acts on them.",
            "Happy to share what we’ve seen, with the data, if it’s useful for a follow-up."],
            foot=("check", "Checked by your PR expert · waiting for your yes")),
        dict(title="Story angles", right="This month", rows=[
            ["The empty-slot finding", "New data from your customers · why now: the busiest month starts"],
            ["Your biggest customer yet", "A milestone with a lesson in it · why now: it just happened"],
            ["Saying no to the obvious feature", "A founder decision · why now: the launch is next week"]],
            foot=("you", "You pick which ones get pitched")),
    ],
    expert="your PR expert",
    check_sub="About 85% of the work is done by agents. The precision-critical 15% is checked by your PR expert, one of our own people, before it reaches you.",
    check=[
        ["does", "Agents", "Find the angles, write the posts and pitches, build the media list and log the coverage."],
        ["check", "Your PR expert", "Checks the media list and every pitch before it reaches you, and the facts in anything said about a customer."],
        ["you", "You", "Approve everything that goes out in your name, and give the interview when one comes."],
    ],
    part_does=["Writes founder posts in your voice", "Writes and posts your announcements",
               "Finds the angles worth pitching", "Builds and keeps your media list",
               "Writes one pitch per reporter", "Logs coverage and keeps the press kit current"],
    part_you=["What goes out in your name", "Which stories get pitched", "Who gets contacted", "The interview, when it comes"],
    faq=[
        ["Can you guarantee coverage?", "No, and nobody honestly can. Allya earns attention: the right angle, to the right reporter, at the right time. It never pays for placement."],
        ["Will the posts sound like me?", "They’re written from your company’s brain, in your voice, not a press-release voice. Tell Allya what’s off and every post after that follows it."],
        ["Who talks to reporters?", "Pitches go out in your name, once you approve each one. If a reporter wants to talk, the interview is yours."],
        ["What goes in the press kit?", "Your story, the facts and the numbers you’re happy to share, written from your brain and approved by you before anyone sees it."],
        ["What about big news, like a raise?", "Tell Allya in a line. It writes the announcement from your brain so the facts are right, your PR expert checks it, and it goes out when you say so."],
        ["Is this just ChatGPT?", ALLYA_CHATGPT.format(rest="find the reporters, send it and follow up")],
    ],
    price="Every post or pitch is a job: it shows its price and waits for your yes before it runs.",
),
# ===================================================================== OPS (blue)
"ops": dict(
    noun="ops",
    jobs_h=("Your ops, ", "kept running", "."),
    intro_q='What does Allya do for ops?',
    intro_a='It keeps every decision in one place with when and why, writes the weekly and investor updates from real numbers, tracks what’s owed and drafts the reminders, and keeps your playbooks current. Our operator checks every number before an update reaches you, and not a rupee moves without your OK. For one ops client, that was 28 tasks completed in 30 days.',
    jobs_sub="Eight jobs that stop things from slipping, all from one brain, so nothing has to be explained twice.",
    jobs=[
        ["Decisions", "Say a decision once. It’s saved with when and why, and every agent works from it.",
         "One record of what’s been decided.", ("You confirm", "That each one is right.")],
        ["Weekly update", "What shipped, what’s stuck and what’s next, written from what actually happened.",
         "An update nobody writes from memory.", ("You approve", "It, before it’s shared.")],
        ["Investor update", "Every month, from real numbers: what happened, what you track, what you need help with.",
         "An update with every number checked.", ("You approve", "It, before it’s sent.")],
        ["Calendar", "Your week planned from your Google Calendar, with meetings booked and moved for you.",
         "Room in your week for the work only you can do.", ("You approve", "Anything that goes on it.")],
        ["Invoices", "Invoices out, and a reminder when one is late.",
         "Reminders drafted for anything overdue.", ("You approve", "Each reminder.")],
        ["Spend", "What you’re spending, and what’s creeping up, flagged before it surprises you.",
         "Spend you can see at a glance.", ("You decide", "What to cut.")],
        ["Playbooks", "How your company does things, written down and kept current.",
         "Playbooks anyone new can follow without asking you.", ("You approve", "Each playbook.")],
        ["Tools", "The tools you pay for, what renews when, and what nobody uses any more.",
         "A renewal list with the unused ones flagged.", ("You decide", "What goes.")],
    ],
    run_h=("One month, ", "from your notes to your investors", "."),
    run_sub="This is how a single job runs. Every job in ops follows the same five steps.",
    run=[
        ["you", "You decide things as you go", "Say each decision in the chat, once.", "Annual plans get two months free from January."],
        ["allya", "Allya keeps it, and drafts", "Every decision is saved with when and why. At month end, the investor update is written from what happened and the numbers you track."],
        ["check", "Our operator checks the numbers", "Every figure in the update, against where it came from, before you see it."],
        ["you", "You approve", "Change anything by saying so. It’s sent when you say yes."],
        ["allya", "It goes out, and next month starts here", "Your investors get it on time, and next month’s update starts from this one."],
    ],
    docs_h=("The admin, ", "already done", "."),
    docs_sub="A weekly update, an investor update and the decisions behind them. This is example work, written the way Allya writes yours.",
    docs=[
        dict(title="Weekly update", right="Week 49", sections=[
            ["Shipped", "The new onboarding flow. Three customer calls, written up."],
            ["Stuck", "The pricing page, waiting on your call about annual plans."],
            ["Next", "The December investor update, and briefs for two interviews."]],
            foot=("you", "Written from your brain · waiting for your yes")),
        dict(title="Investor update", right="December", text=[
            "This month: two new customers, and the onboarding flow our customers asked for is live.",
            "We moved the sales hire to March to keep cash for the spring. Where you can help: introductions to heads of operations at logistics companies."],
            foot=("check", "Numbers checked by our operator · waiting for your yes")),
        dict(title="Decisions", right="This week", rows=[
            ["Annual plans get two months free", "From 1 January · why: closes the year faster"],
            ["The sales hire waits until March", "Why: cash first"],
            ["Fridays stay free of calls", "Why: time for the work only you can do"]],
            foot=("you", "Saved to your brain once you confirm")),
    ],
    expert="our operator",
    check_sub="About 85% of the work is done by agents. The precision-critical 15% is checked by our operator, one of our own people, before it reaches you.",
    check=[
        ["does", "Agents", "Keep the decisions, write the updates, track invoices, spend and renewals, and plan your week."],
        ["check", "Our operator", "Checks every number before it reaches you: in the investor update, the invoices and the spend."],
        ["you", "You", "Confirm the decisions and approve what goes out. Not a rupee moves without your OK."],
    ],
    part_does=["Keeps every decision in one place", "Writes the weekly and investor updates",
               "Chases late invoices", "Flags creeping spend and unused tools",
               "Plans your week", "Writes your playbooks down"],
    part_you=["Everything that gets decided", "What goes to your team and your investors", "Where the money goes",
              "Tax, legal and compliance, with the people you trust for them"],
    faq=[
        ["Does it replace my accountant?", "No. Allya keeps the company running around your accountant and lawyer, not instead of them. Your tax, legal and compliance stay with the people you trust for them."],
        ["Can it move money?", "No. It tracks what’s owed and what’s spent, and drafts the reminders. Not a rupee moves without your OK."],
        ["Where do the numbers come from?", "From your company’s brain: what you tell Allya and the tools you connect. Our operator checks every number before an update reaches you."],
        ["Does it work with my calendar?", "Yes. Google Calendar connects right after onboarding, and nothing goes on it without your yes."],
        ["What happens when I decide something?", "Say it in the chat once. It’s saved with when and why, and every post, email and update after that follows it."],
        ["Is this just ChatGPT?", ALLYA_CHATGPT.format(rest="find the numbers, check them and send it")],
    ],
    price="Every update or playbook is a job: it shows its price and waits for your yes before it runs.",
),
}

# ===================================================================== the page around the words
from html import escape as _e

NAMES = {"marketing": "Marketing", "sales": "Sales", "hiring": "Hiring", "pr": "PR", "ops": "Ops"}
ORDER = ["marketing", "sales", "hiring", "pr", "ops"]
SIGNUP = "https://victorious-bay-07bad2f00.7.azurestaticapps.net/signup"
LOGIN = "https://victorious-bay-07bad2f00.7.azurestaticapps.net/login"
ARROW = '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M4 10h11m0 0-4.5-4.5M15 10l-4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DOWN = '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M6 2v8m0 0L2.5 6.5M6 10l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BEGIN = "<!-- ===== dept sections: written by tools/make_depts.py from tools/dept_sections.py. Edit the words there, not here. ===== -->"
START = "<!-- ===== dept sections"  # what BEGIN starts with, and the bare marker in a fresh template
END = "<!-- ===== /dept sections ===== -->"


def h(parts):
    a, em, b = parts
    return f"{_e(a)}<em>{_e(em)}</em>{_e(b)}"


def shead(n, label, hid, title, sub, tag="h2"):
    return (f'      <div class="shead rv">\n'
            f'        <div><p class="label">{n} · {label}</p><{tag} class="h" id="{hid}">{h(title)}</{tag}></div>\n'
            f'        <p class="sub">{_e(sub)}</p>\n'
            f'      </div>\n')


def doc(d):
    out = [f'        <article class="doc rv" style="--d:{d["i"]}">',
           f'          <div class="doc-head"><i class="jdot" aria-hidden="true"></i><b>{_e(d["title"])}</b><span class="right">{_e(d["right"])}</span></div>',
           '          <div class="doc-body">']
    if d.get("subject"):
        out.append(f'            <p class="doc-subj">Subject: <b>{_e(d["subject"])}</b></p>')
    for p in d.get("text", []):
        out.append(f'            <p class="doc-text">{_e(p)}</p>')
    for k, v in d.get("sections", []):
        out.append(f'            <div class="doc-sec"><p class="doc-k">{_e(k)}</p><p class="doc-text">{_e(v)}</p></div>')
    if d.get("rows"):
        out.append('            <ul class="doc-list">' + "".join(f"<li><b>{_e(a)}</b><small>{_e(b)}</small></li>" for a, b in d["rows"]) + "</ul>")
    out.append('          </div>')
    state, text = d["foot"]
    out.append(f'          <p class="doc-foot {state}"><i aria-hidden="true"></i>{_e(text)}</p>')
    out.append('        </article>')
    return "\n".join(out)


def footer(key):
    svc = "".join(f'<li><a href="{k}.html"' + (' aria-current="page"' if k == key else "") + f">{NAMES[k]}</a></li>" for k in ORDER)
    return f"""    <footer class="foot">
      <div class="in">
        <div class="brand"><img src="assets/zeroto10-logo.png" alt="ZeroTo10" width="149" height="44" loading="lazy" /><p>The brain for your startup. Agents that run the work.</p></div>
        <div><h3>Allya</h3><ul><li><a href="index.html">Home</a></li><li><a href="index.html#what">What we do</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="linkedin.html">LinkedIn</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="about.html">About us</a></li><li><a href="{SIGNUP}" data-link="signup">Sign up</a></li><li><a href="{LOGIN}" data-link="login">Log in</a></li></ul></div>
        <div><h3>Services</h3><ul>{svc}</ul></div>
        <div><h3>Compare</h3><ul><li><a href="allya-vs-marketing-agency.html">Allya or an agency</a></li><li><a href="linkedin-ghostwriter-cost-india.html">LinkedIn ghostwriter cost</a></li></ul></div>
        <div><h3>Contact</h3><ul><li><a href="mailto:sanshat@zeroto10.in">sanshat@zeroto10.in</a></li><li><a href="#start">Hand Allya your first task</a></li></ul></div>
      </div>
      <div class="legal"><span>Allya is made by ZeroTo10, a registered partnership firm in Faridabad, Haryana, India.</span><span class="legal-links"><a href="https://www.zeroto10.xyz/privacy/" data-link="privacy">Privacy</a><a href="https://www.zeroto10.xyz/terms/" data-link="terms">Terms</a><span>© 2026 ZeroTo10</span></span></div>
    </footer>"""


def render(key):
    c = CONTENT[key]
    name = NAMES[key]
    your = f"your {c['noun']}"
    jobs = "\n".join(
        f'        <li class="job rv" style="--d:{i % 4}"><div class="job-top"><i class="jdot" aria-hidden="true"></i><b>{_e(t)}</b></div>'
        f'<p>{_e(does)}</p><dl><div><dt>You get</dt><dd>{_e(get)}</dd></div><div class="yours"><dt>{_e(yl)}</dt><dd>{_e(yv)}</dd></div></dl></li>'
        for i, (t, does, get, (yl, yv)) in enumerate(c["jobs"]))
    who = {"you": "You", "allya": "Allya", "check": "A person"}
    steps = []
    for i, st in enumerate(c["run"]):
        by, title, text = st[0], st[1], st[2]
        say = f'<p class="dsay">“{_e(st[3])}”</p>' if len(st) > 3 else ""
        steps.append(f'        <li class="stp by-{by} rv" style="--d:{i}"><div class="stp-top"><span class="snum">{i + 1}</span><span class="stp-who">{who[by]}</span></div>'
                     f'<b>{_e(title)}</b>{say}<p>{_e(text)}</p></li>')
    docs = []
    for i, d in enumerate(c["docs"]):
        docs.append(doc(dict(d, i=i)))
    check = "\n".join(f'            <div class="drow {k}"><span>{_e(a)}</span><span>{_e(b)}</span></div>' for k, a, b in c["check"])
    does = "".join(f"<li>{_e(x)}</li>" for x in c["part_does"])
    yours = "".join(f"<li>{_e(x)}</li>" for x in c["part_you"])
    faq = "\n".join(f'          <details><summary>{_e(q)}<i aria-hidden="true"></i></summary><p>{_e(a)}</p></details>' for q, a in c["faq"])
    expert = c["expert"]
    return f"""{BEGIN}
<div class="dx" id="more">
  <a class="peek" href="#jobs"><i aria-hidden="true"></i>Everything Allya does for {_e(your)}{DOWN}</a>

  <!-- 01 · the jobs Allya runs here -->
  <section id="jobs" aria-labelledby="jobsH">
    <div class="in">
{shead("01", "What Allya runs", "jobsH", c["jobs_h"], c["jobs_sub"], tag="h1")}      <p class="sub rv" style="max-width:68ch;margin:-24px 0 56px"><b style="color:var(--fg);font-weight:500">{_e(c["intro_q"])}</b> {_e(c["intro_a"])}</p>
      <ul class="jobs">
{jobs}
      </ul>
    </div>
  </section>

  <!-- 02 · one job, start to finish -->
  <section aria-labelledby="runH">
    <div class="in">
{shead("02", "One job, start to finish", "runH", c["run_h"], c["run_sub"])}      <ol class="run">
{chr(10).join(steps)}
      </ol>
    </div>
  </section>

  <!-- 03 · example work -->
  <section aria-labelledby="docsH">
    <div class="in">
{shead("03", "Example work", "docsH", c["docs_h"], c["docs_sub"])}      <div class="docs">
{chr(10).join(docs)}
      </div>
    </div>
  </section>

  <!-- 04 · the check -->
  <section aria-labelledby="chkH">
    <div class="in checkg">
      <div class="rv">
        <p class="label">04 · The check</p>
        <h2 class="h" id="chkH">A <em>person</em> checks what matters.</h2>
        <p class="sub">{_e(c["check_sub"])}</p>
        <div class="split" aria-hidden="true"><div class="bar85"><i></i><i></i></div><div class="split-k"><span>85% agents</span><span>15% {_e(expert)}</span></div></div>
        <a class="floor-link" href="how-it-works.html" style="margin-top:24px">How a person checks every job <span aria-hidden="true">→</span></a>
      </div>
      <div class="drows rv" style="--d:2">
{check}
      </div>
    </div>
  </section>

  <!-- 05 · what Allya does, what stays with you -->
  <section aria-labelledby="partH">
    <div class="in">
{shead("05", "Your part", "partH", ("Allya does the work. ", "You make the calls", "."), "What Allya does, you never have to do again. What you decide stays yours.")}      <div class="two">
        <div class="col rv" style="--d:1"><h3>Allya does</h3><ul>{does}</ul></div>
        <div class="col yours rv" style="--d:2"><h3>You decide</h3><ul>{yours}</ul></div>
      </div>
    </div>
  </section>

  <!-- 06 · questions -->
  <section aria-labelledby="faqH">
    <div class="in faqgrid">
      <div class="rv">
        <p class="label">06 · Questions</p>
        <h2 class="h" id="faqH">What founders ask about <em>{_e(c["noun"])}</em>.</h2>
        <p class="sub">Ask anything else in the chat at the top of this page, or on your onboarding call.</p>
      </div>
      <div class="faq rv" style="--d:1">
{faq}
      </div>
    </div>
  </section>

  <!-- 07 · the price, in one line -->
  <section class="strip-s" aria-labelledby="priceH">
    <div class="in strip rv">
      <div>
        <p class="label">07 · Price</p>
        <h2 id="priceH">₹1,000 a month + <em>pay per job</em>.</h2>
        <p>For initial customers. {_e(c["price"])} Billed once, at the end of the month.</p>
      </div>
      <a class="floor-link" href="pricing.html">How pricing works <span aria-hidden="true">→</span></a>
    </div>
  </section>

  <!-- 08 · the close: the same as every page's -->
  <section id="start" aria-labelledby="startH">
    <div class="close rv">
      <p class="label">08 · Start</p>
      <h2 class="h" id="startH">Hand Allya your <em>first task</em>.</h2>
      <p class="sub">Discuss it. Approve it. Allya does it.</p>
      <div class="box">
        <form id="startForm" autocomplete="off">
          <label class="sr" for="startTask">Your first task for Allya</label>
          <input id="startTask" name="task" type="text" placeholder="Hand Allya your first task…" />
          <button type="submit" aria-label="Hand it to Allya">{ARROW}</button>
        </form>
        <p class="note" id="startNote" aria-live="polite"></p>
      </div>
      <p class="fine">Already have an account? <a href="{LOGIN}" data-link="login">Log in</a></p>
    </div>
  </section>

{footer(key)}
</div>
{END}"""


BANNED = ["on the way", "On the way", "live today", "Live now", "Not today", "roadmap", "WhatsApp", "cofounder",
          "fractional", "first 50", "six months", "6 months", "$", "credits", "revolution", "seamless", "supercharge", "unlock"]


def lint(key):
    """The canon's rules, checked on the words (not the markup)."""
    c = CONTENT[key]
    words = repr(c)
    for b in BANNED:
        if b in words:
            raise SystemExit(f"{key}: says {b!r}")
    assert len(c["jobs"]) == 8, f"{key}: {len(c['jobs'])} jobs (the grid wants 8)"
    assert len(c["run"]) == 5 and len(c["docs"]) == 3 and len(c["check"]) == 3, key
    assert len(c["faq"]) >= 5, key


def swap(html, key):
    """Put this department's sections between the markers (a fresh template has the bare pair)."""
    lint(key)
    assert html.count(START) == 1 and html.count(END) == 1, "dept sections markers missing or doubled"
    i = html.index(START); j = html.index(END) + len(END)
    return html[:i] + render(key) + html[j:]
