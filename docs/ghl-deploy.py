#!/usr/bin/env python3
"""
Soul Prosperity — GHL Deployment Script
Runs from your local machine (no network restrictions).

Usage:
  python3 ghl-deploy.py

What this does:
  1. Creates custom field: quiz_result
  2. Creates 20 email templates (5 per persona × 4 sequences)
  3. Prints a workflow JSON blueprint to paste into GHL
  4. Prints FastPayDirect redirect checklist

Requirements: python3 (built-in urllib only — no pip needed)
"""

import json
import urllib.request
import urllib.error
import time
import sys

# ─── CREDENTIALS ──────────────────────────────────────────────────────────────
LOCATION_ID = "ucphPUkSafuQF0ZCZh1T"
PIT_KEY      = "pit-d3256f67-0823-4596-a48f-ba14c68e1704"
BASE_URL     = "https://services.leadconnectorhq.com"
SENDER_EMAIL = "terrance@inspirebuildmotivate.com"
SENDER_NAME  = "Terrance Gee | Soul Prosperity"

HEADERS = {
    "Authorization": f"Bearer {PIT_KEY}",
    "Content-Type":  "application/json",
    "Version":       "2021-07-28",
}

# ─── HTTP HELPER ──────────────────────────────────────────────────────────────
def ghl(method, path, payload=None):
    url  = f"{BASE_URL}{path}"
    data = json.dumps(payload).encode() if payload else None
    req  = urllib.request.Request(url, data=data, headers=HEADERS, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"  ⚠️  {method} {path} → {e.code}: {body[:200]}")
        return None
    except Exception as e:
        print(f"  ❌ {method} {path} → {e}")
        return None

def step(msg): print(f"\n{'─'*60}\n{msg}")
def ok(msg):   print(f"  ✅ {msg}")
def warn(msg): print(f"  ⚠️  {msg}")

# ─── CHECKOUT URLS ────────────────────────────────────────────────────────────
CHECKOUT = {
    "seedling": "https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2",
    "builder":  "https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3",
    "operator": "https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5",
    "scaler":   "https://skool.com/money-masters-academy-5443/about",
}

# ─── EMAIL COPY ───────────────────────────────────────────────────────────────
EMAILS = {

# ══════════════════════════════════════════════════════════════════
# SEQUENCE 1: SP — Kingdom Seedling  (quiz_result = seedling)
# ══════════════════════════════════════════════════════════════════
"seedling": [
  {
    "name": "SP-Seedling-Day0",
    "day":  0,
    "subject": "{{contact.first_name}} — Your quiz result: here's what it means",
    "html": """<p>Hey {{contact.first_name}},</p>
<p>You just took the Soul Prosperity quiz and your result came back: <strong>The Overthinker.</strong></p>
<p>That's not a dig. That's a diagnosis.</p>
<p>You have real ideas. Real experiences that could genuinely help people. But somewhere between the idea and the first sentence, something stops you. You get in your own head. You keep waiting to feel ready, qualified, or inspired enough.</p>
<p>Here's the thing nobody tells you: <em>that wait is the block.</em></p>
<p>Not your lack of talent. Not your schedule. The wait.</p>
<p>Habakkuk 2:2 says "Write the vision and make it plain." Notice it didn't say "only if you feel ready."</p>
<p>I built my first eBook in 7 days. I wasn't ready. I didn't feel qualified. I just started. And that PDF has generated income every month since.</p>
<p>Your starter resource is a $7 download called <strong>"How to Write a 40-Page eBook (Even If You've Never Written a Grocery List)"</strong> — the exact framework I used.</p>
<p>👉 <a href="{url}"><strong>Grab it here →</strong></a></p>
<p>More coming tomorrow.</p>
<p>— Terrance Gee<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["seedling"])
  },
  {
    "name": "SP-Seedling-Day1",
    "day":  1,
    "subject": "You're waiting for permission you already have",
    "html": """<p>{{contact.first_name}},</p>
<p>Most people who take this quiz don't do anything with the result. They read it, say "yep, that's me," and go back to the exact same loop.</p>
<p>I don't want that to be you.</p>
<p>Here's what I know about overthinkers: the problem isn't that you don't know what to write. It's that you're trying to build the whole house before you pour the foundation.</p>
<p><strong>The fix is simpler than you think:</strong></p>
<p>Open a blank document right now. Write 12 chapter titles — not perfect ones, just 12 topics you could write about. That's your book on a single page. One page. That's all you need to start.</p>
<p>From there, you write how you talk. You don't try to sound like an author. You write like you're explaining something to a friend across the table. That's what converts.</p>
<p>That's the system I walk you through in the eBook. Step by step. No overwhelm.</p>
<p>👉 <a href="{url}"><strong>$7. Instant download. Start today →</strong></a></p>
<p>The only way out of the overthinking loop is through the first sentence.</p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["seedling"])
  },
  {
    "name": "SP-Seedling-Day3",
    "day":  3,
    "subject": "The real reason you haven't started yet",
    "html": """<p>{{contact.first_name}},</p>
<p>Overthinking isn't a personality trait. It's a fear response. And it's usually protecting one of three things:</p>
<ol>
<li>Fear that your story isn't good enough</li>
<li>Fear that you'll put yourself out there and nobody will care</li>
<li>Fear that you'll finally commit and then fail</li>
</ol>
<p>The problem is — none of those fears go away by waiting. They only get louder.</p>
<p>The thing that silences them? The first draft. The messy, imperfect, 40-page document that nobody else has to see until you're ready.</p>
<p><strong>You are more qualified than you think.</strong> Your story didn't break you. It built you. Somebody out there is waiting on the exact version that only you can tell.</p>
<p>👉 <a href="{url}"><strong>$7. Grab the framework today →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["seedling"])
  },
  {
    "name": "SP-Seedling-Day5",
    "day":  5,
    "subject": "What happens after you write the first page",
    "html": """<p>{{contact.first_name}},</p>
<p>The hardest part isn't the middle. It isn't even the ending.</p>
<p>It's the first page.</p>
<p>Once you get through it — even if it's rough, even if you throw it out — something shifts. You realize you can do this.</p>
<p>After that, it's just a system. Story → Lesson → Faith Factor → Action Step. Repeat 12 times. That's your book.</p>
<p>I've watched blue-collar believers — plumbers, HVAC techs, truck drivers — write and publish real books using this exact framework. None of them felt ready. All of them are glad they did it.</p>
<p><strong>Your first eBook doesn't have to be your best eBook. It just has to exist.</strong></p>
<p>👉 <a href="{url}"><strong>Grab the framework for $7 — 30-day guarantee →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["seedling"])
  },
  {
    "name": "SP-Seedling-Day7",
    "day":  7,
    "subject": "Last call — one thing I want you to know",
    "html": """<p>{{contact.first_name}},</p>
<p>I've sent you a few emails this week. I don't want to keep filling your inbox if this isn't for you.</p>
<p>But before I pull back, I want to say one thing: <strong>Your story matters.</strong></p>
<p>People read it. People share it. People message to say "I needed this." That's what's waiting on the other side of that first page.</p>
<p>If you're ready to finally write yours:</p>
<p>👉 <a href="{url}"><strong>How to Write a 40-Page eBook — $7 →</strong></a></p>
<p>If not, no worries. You're always welcome back when the time is right.</p>
<p>Write the vision. Make it plain.</p>
<p>— Terrance Gee<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["seedling"])
  },
],

# ══════════════════════════════════════════════════════════════════
# SEQUENCE 2: SP — Grinding Builder  (quiz_result = builder)
# ══════════════════════════════════════════════════════════════════
"builder": [
  {
    "name": "SP-Builder-Day0",
    "day":  0,
    "subject": "{{contact.first_name}} — Your result: The Story Holder",
    "html": """<p>Hey {{contact.first_name}},</p>
<p>Your Soul Prosperity quiz result: <strong>The Story Holder.</strong></p>
<p>You've been through real things. Seasons that would have broken most people. And somewhere in the back of your mind, you know your story has value — but you've been holding it in.</p>
<p>Not because you don't have something to say. Because you don't feel qualified enough to say it.</p>
<p>Revelation 12:11 says <em>"They overcame by the word of their testimony."</em></p>
<p>Your testimony is your product. The things you survived, the lessons you learned, the faith that kept you going — that's what someone else needs to read right now.</p>
<p>I built the eBook + Audiobook Bundle specifically for people at your stage. The eBook gives you the framework. The audiobook means you can absorb it in the truck, on the job, between calls.</p>
<p>👉 <a href="{url}"><strong>$17. Instant access to both →</strong></a></p>
<p>More tomorrow.</p>
<p>— Terrance<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["builder"])
  },
  {
    "name": "SP-Builder-Day1",
    "day":  1,
    "subject": "You are qualified. Here's why.",
    "html": """<p>{{contact.first_name}},</p>
<p>The #1 thing I hear from Story Holders: "I don't feel qualified to write about this."</p>
<p>Let me ask you something.</p>
<p>Did you live through what you went through? Did you survive it, learn from it, come out the other side? Then you're qualified. Not because you have a degree. Because you have a testimony that somebody else needs.</p>
<p>Credentials don't make the story powerful. <strong>Honesty does.</strong></p>
<p>The most effective eBooks I've read weren't written by experts with 10 letters after their name. They were written by real people, saying real things, about what actually happened to them.</p>
<p>That's exactly what you have. You just haven't packaged it yet.</p>
<p>The eBook + Audiobook Bundle walks you through how to take your raw story and structure it into a product people will pay for.</p>
<p>👉 <a href="{url}"><strong>Grab both for $17 →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["builder"])
  },
  {
    "name": "SP-Builder-Day3",
    "day":  3,
    "subject": "The one person your story was made for",
    "html": """<p>{{contact.first_name}},</p>
<p>Here's the writing secret that changed everything for me:</p>
<p><strong>Stop writing for everyone. Write for one person.</strong></p>
<p>When you try to reach everybody, you connect with nobody. But when you picture one specific person — the exact version of yourself 3 years ago — and write directly to them, everything changes.</p>
<p>The writing gets more honest. More specific. More powerful.</p>
<p>That one person is the reason your story needs to be published. They're out there right now, looking for exactly what you've been through and what you learned on the other side.</p>
<p>The eBook + Audiobook Bundle teaches you how to find that one person and write directly to them.</p>
<p>👉 <a href="{url}"><strong>$17. Your story, packaged into a product →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["builder"])
  },
  {
    "name": "SP-Builder-Day5",
    "day":  5,
    "subject": "The messy first draft is the point",
    "html": """<p>{{contact.first_name}},</p>
<p>The first draft is supposed to be bad.</p>
<p>Every author you've ever read submitted a terrible first draft. The difference between people who publish and people who don't isn't talent. It's willingness to write the messy version anyway.</p>
<p>The edit is where it becomes good. But you can't edit a blank page.</p>
<p>Your assignment: open a blank doc and write one chapter. Any chapter. Don't edit. Don't reread. Just write.</p>
<p>The eBook + Audiobook Bundle gives you the structure (Story → Lesson → Faith Factor → Action Step) so you're never staring at a blank page.</p>
<p>👉 <a href="{url}"><strong>$17. Start the first draft today →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["builder"])
  },
  {
    "name": "SP-Builder-Day7",
    "day":  7,
    "subject": "This is the last one (for now)",
    "html": """<p>{{contact.first_name}},</p>
<p>This is my last email for a while on this topic.</p>
<p>But I want to leave you with this:</p>
<p>The blue-collar believers who are building Kingdom businesses all had one thing in common. At some point, they decided they were done waiting to feel ready. They picked up the pen. And started.</p>
<p><strong>The framework exists. The system exists. All you need to do is use it.</strong></p>
<p>👉 <a href="{url}"><strong>eBook + Audiobook Bundle — $17 — 30-day guarantee →</strong></a></p>
<p>When you're ready, I'm here.</p>
<p>— Terrance Gee<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["builder"])
  },
],

# ══════════════════════════════════════════════════════════════════
# SEQUENCE 3: SP — Kingdom Operator  (quiz_result = operator)
# ══════════════════════════════════════════════════════════════════
"operator": [
  {
    "name": "SP-Operator-Day0",
    "day":  0,
    "subject": "{{contact.first_name}} — Your result: The Inconsistent Starter",
    "html": """<p>Hey {{contact.first_name}},</p>
<p>Quiz result: <strong>The Inconsistent Starter.</strong></p>
<p>You've started. Maybe more than once. There's a Google Doc somewhere with the beginning of your book. A notes app full of chapter ideas. Maybe even a few pages from six months ago.</p>
<p>But life keeps interrupting. And you keep restarting.</p>
<p>Here's the truth: <strong>the problem isn't motivation. It's the system.</strong></p>
<p>You don't have a system that works around your real life as a blue-collar business owner — a life with job sites, early mornings, and zero margin for error.</p>
<p>The Online Course Bundle was built for exactly where you are. Full eBook + audiobook + paperback + the Modern eBook Blueprint Mastery video course. A 30-day implementation roadmap.</p>
<p>👉 <a href="{url}"><strong>$67. Lifetime access →</strong></a></p>
<p>More coming tomorrow.</p>
<p>— Terrance<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["operator"])
  },
  {
    "name": "SP-Operator-Day1",
    "day":  1,
    "subject": "20 minutes. That's the whole system.",
    "html": """<p>{{contact.first_name}},</p>
<p>You're not lazy. You're just trying to do it wrong.</p>
<p>You're trying to find big blocks of time — 2, 3, 4 hours — to sit down and write. And on the days when those blocks don't appear (which is most days), nothing happens.</p>
<p><strong>The fix: 20-minute daily sessions.</strong></p>
<p>Same time every day. I write at 5am. Some guys do it at lunch. Some do it after the kids go to bed. Doesn't matter when. What matters is every day.</p>
<p>20 minutes × 7 days = a complete first draft.</p>
<p>Here's the other thing: you stop restarting. Pick up wherever you left off — even if it's been weeks. The chapters don't care about the gap.</p>
<p>The Modern eBook Blueprint Mastery course inside the bundle walks you through a 30-day roadmap. Day by day.</p>
<p>👉 <a href="{url}"><strong>$67. Stop restarting. Start finishing →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["operator"])
  },
  {
    "name": "SP-Operator-Day3",
    "day":  3,
    "subject": "The architecture your business needs",
    "html": """<p>{{contact.first_name}},</p>
<p>Proverbs 16:3: <em>"Commit your work to the LORD, and your plans will be established."</em></p>
<p>You've committed the hustle. You've put in the hours. Now it's time to commit the architecture.</p>
<p>What does that mean? Building systems that run under order — not just under your energy. Because right now, every time life interrupts, the whole thing stalls. Not because you're weak. Because you don't have a system that holds when you can't.</p>
<p><strong>Kingdom Systems aren't just efficient. They're obedient.</strong></p>
<p>The Online Course Bundle teaches you how to build the complete system: write it, publish it, market it, automate it.</p>
<p>👉 <a href="{url}"><strong>$67. Build the system, not just the hustle →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["operator"])
  },
  {
    "name": "SP-Operator-Day5",
    "day":  5,
    "subject": "What your inconsistency is actually telling you",
    "html": """<p>{{contact.first_name}},</p>
<p>Inconsistency isn't about willpower. It's about not having a system that fits your real constraints.</p>
<p>Think about it: you're consistent at showing up to your job. Consistent at feeding your family. Consistent at your faith practices. You're not an inconsistent person — you're a person trying to use a system that wasn't built for your life.</p>
<p>A 20-minute daily writing habit, a chapter-by-chapter template, and a 30-day roadmap? That fits your real life. It's not inspiration-dependent.</p>
<p>Proverbs 21:5 — <em>the plans of the diligent lead to abundance.</em></p>
<p>👉 <a href="{url}"><strong>$67. The plan that fits your real life →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["operator"])
  },
  {
    "name": "SP-Operator-Day7",
    "day":  7,
    "subject": "One more thing before I go quiet",
    "html": """<p>{{contact.first_name}},</p>
<p>Last email for a while. I want to give you one assignment:</p>
<p><strong>Tell one person your book deadline.</strong></p>
<p>Pick a date 30 days from today. Write it on a piece of paper. Tell your wife, your business partner, your accountability buddy — and say: "I'm publishing my eBook on [date]."</p>
<p>A plan nobody knows about is easy to abandon. A plan somebody else knows about has a different kind of weight.</p>
<p>When you're ready for the system that makes that deadline achievable:</p>
<p>👉 <a href="{url}"><strong>$67. Online Course Bundle — lifetime access — 30-day guarantee →</strong></a></p>
<p>You've started before. This time, finish it.</p>
<p>— Terrance Gee<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["operator"])
  },
],

# ══════════════════════════════════════════════════════════════════
# SEQUENCE 4: SP — Kingdom Scaler  (quiz_result = scaler)
# ══════════════════════════════════════════════════════════════════
"scaler": [
  {
    "name": "SP-Scaler-Day0",
    "day":  0,
    "subject": "{{contact.first_name}} — Your result: The Ready Builder",
    "html": """<p>Hey {{contact.first_name}},</p>
<p>Quiz result: <strong>The Ready Builder.</strong></p>
<p>You have the story. You have the confidence. You have the drive. What you need now is the complete system and a community of builders doing the same thing at your level.</p>
<p>Here's what I see happening with scalers: you've outgrown your current environment. The people around you don't understand why you're trying to build something. You're grinding in isolation and it's slowing you down.</p>
<p>That changes today.</p>
<p><strong>Money Masters Academy</strong> — a private community of blue-collar Christian business owners at your exact level. Live monthly coaching calls with me. Full Kingdom Systems curriculum included.</p>
<p>👉 <a href="{url}"><strong>7-day free trial. No credit card required →</strong></a></p>
<p>More tomorrow.</p>
<p>— Terrance<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["scaler"])
  },
  {
    "name": "SP-Scaler-Day1",
    "day":  1,
    "subject": "The ceiling you've hit and why it's not about skill",
    "html": """<p>{{contact.first_name}},</p>
<p>Jeremiah 29:11 — <em>"For I know the plans I have for you, declares the LORD, plans to prosper you and not to harm you."</em></p>
<p>You've proven you can start. You've proven you can survive.</p>
<p>The next level isn't about doing more. It's about doing it with people who challenge your thinking and share real frameworks — not inspiration content.</p>
<p>The bottleneck isn't your work ethic or your ideas. It's that you're making decisions in a vacuum. You don't have anyone in your circle who's done what you're trying to do.</p>
<p>That's what the community fixes.</p>
<p>Inside Money Masters Academy you'll find builders who have already published their first book, built their first automated income stream, and are now scaling. They share what worked, what didn't, and what they'd do differently.</p>
<p>👉 <a href="{url}"><strong>Start your free 7-day trial today →</strong></a></p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["scaler"])
  },
  {
    "name": "SP-Scaler-Day3",
    "day":  3,
    "subject": "Write your 12-chapter outline today",
    "html": """<p>{{contact.first_name}},</p>
<p>Here's your assignment. Not tomorrow. <strong>Today.</strong></p>
<p>Open a blank document and write 12 chapter titles. Doesn't matter if they're perfect. Just write 12 topics you could speak on for 30 minutes each.</p>
<p>That's your book on one page.</p>
<p>When you post that outline in the Money Masters Academy community, two things happen:</p>
<ol>
<li>You get real feedback from people who've been through it</li>
<li>You make a public commitment that turns intention into action</li>
</ol>
<p>Jeremiah 29:11 — He has plans to prosper you. Act like it.</p>
<p>👉 <a href="{url}"><strong>Join the community and post your outline today →</strong></a></p>
<p>7-day free trial. Cancel anytime if it's not for you.</p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["scaler"])
  },
  {
    "name": "SP-Scaler-Day5",
    "day":  5,
    "subject": "What separates builders from thinkers",
    "html": """<p>{{contact.first_name}},</p>
<p>I've watched hundreds of people go through the quiz. And the ones who actually build — who write the book, launch the product, create the income — they have one thing in common:</p>
<p><strong>They do the next thing before they feel ready.</strong></p>
<p>Not the whole plan. Just the next thing.</p>
<p>For you, right now, the next thing is probably one of these:</p>
<ul>
<li>Write your 12-chapter outline</li>
<li>Set a publish date and tell someone</li>
<li>Join a community that holds you to it</li>
</ul>
<p>The Ready Builder has all the raw materials. The only thing left is execution with accountability.</p>
<p>👉 <a href="{url}"><strong>7-day free trial — then $47/month →</strong></a></p>
<p>Annual plan: $247/year (saves $317 vs. monthly).</p>
<p>— Terrance</p>""".replace("{url}", CHECKOUT["scaler"])
  },
  {
    "name": "SP-Scaler-Day7",
    "day":  7,
    "subject": "The last thing I'll say about this",
    "html": """<p>{{contact.first_name}},</p>
<p>Last email.</p>
<p>You have everything you need to do this. You're not waiting on more knowledge, more time, or more permission. You're waiting on environment.</p>
<p>The right environment makes the work happen. The wrong one makes the same person sit on the same ideas indefinitely.</p>
<p>Money Masters Academy is the right environment. I built it specifically for people at your stage — blue-collar Christian builders who are done with the isolation loop.</p>
<p>👉 <a href="{url}"><strong>Your free 7-day trial →</strong></a></p>
<p>Then $47/month. Annual plan: $247/year.</p>
<p>Cancel before day 7 and you won't be charged a thing.</p>
<p><strong>Your tribe is waiting.</strong></p>
<p>— Terrance Gee<br>Soul Prosperity</p>""".replace("{url}", CHECKOUT["scaler"])
  },
],

} # end EMAILS

# ─── STEP 1: TEST CONNECTION ───────────────────────────────────────────────────
step("STEP 0 — Testing GHL connection")
result = ghl("GET", f"/locations/{LOCATION_ID}")
if result and result.get("location"):
    ok(f"Connected to: {result['location'].get('name', LOCATION_ID)}")
else:
    print("  ❌ Could not connect to GHL. Check your PIT key and Location ID.")
    sys.exit(1)

# ─── STEP 2: CREATE CUSTOM FIELD ──────────────────────────────────────────────
step("STEP 1 — Creating custom field: quiz_result")

# Check if field already exists
existing_fields = ghl("GET", f"/locations/{LOCATION_ID}/customFields")
existing_names  = []
quiz_field_id   = None

if existing_fields and existing_fields.get("customFields"):
    existing_names = [f["name"] for f in existing_fields["customFields"]]
    for f in existing_fields["customFields"]:
        if f["name"].lower() in ("quiz_result", "quiz result"):
            quiz_field_id = f["id"]
            ok(f"quiz_result field already exists (id: {quiz_field_id})")
            break

if not quiz_field_id:
    resp = ghl("POST", f"/locations/{LOCATION_ID}/customFields", {
        "name":        "quiz_result",
        "dataType":    "TEXT",
        "placeholder": "seedling | builder | operator | scaler"
    })
    if resp and resp.get("customField"):
        quiz_field_id = resp["customField"]["id"]
        ok(f"Created quiz_result field (id: {quiz_field_id})")
    else:
        warn("Could not create custom field — may need to create manually in GHL → Settings → Custom Fields")

# ─── STEP 3: CREATE EMAIL TEMPLATES ───────────────────────────────────────────
step("STEP 2 — Creating 20 email templates")

template_ids = {}  # {name: id}
total = sum(len(v) for v in EMAILS.values())
count = 0

for persona, emails in EMAILS.items():
    print(f"\n  Persona: {persona}")
    template_ids[persona] = []
    for email in emails:
        count += 1
        resp = ghl("POST", f"/locations/{LOCATION_ID}/templates", {
            "name":       email["name"],
            "type":       "email",
            "subject":    email["subject"],
            "html":       email["html"],
            "fromName":   SENDER_NAME,
            "fromEmail":  SENDER_EMAIL,
        })
        if resp and (resp.get("template") or resp.get("id")):
            tid = resp.get("template", {}).get("id") or resp.get("id")
            template_ids[persona].append({"name": email["name"], "id": tid, "day": email["day"]})
            ok(f"[{count}/{total}] {email['name']} (day {email['day']}) → id:{tid}")
        else:
            warn(f"[{count}/{total}] {email['name']} — failed (will need manual creation)")
            template_ids[persona].append({"name": email["name"], "id": None, "day": email["day"]})
        time.sleep(0.3)  # rate limit buffer

# ─── STEP 4: PRINT WORKFLOW BLUEPRINT ─────────────────────────────────────────
step("STEP 3 — GHL Workflow (manual setup required)")

print("""
  GHL workflows cannot be fully created via API.
  Use this blueprint to build the workflow in GHL → Automation → Workflows:

  ┌─────────────────────────────────────────────────────────────┐
  │  WORKFLOW: "Soul Prosperity — Quiz Funnel Lead Router"      │
  │                                                             │
  │  TRIGGER: Inbound Webhook                                   │
  │                                                             │
  │  ACTION 1: Create/Update Contact                            │
  │    Map: firstName → First Name                              │
  │    Map: email → Email                                       │
  │                                                             │
  │  ACTION 2: Set Custom Field                                 │
  │    Field: quiz_result                                       │
  │    Value: {{quiz_result}} (from webhook data)               │
  │                                                             │
  │  ACTION 3: If/Else Branch                                   │
  │    Branch A: quiz_result = "seedling"                       │
  │      → Add Tag: quiz-seedling                               │
  │      → [Email steps: 5 emails for seedling sequence]        │
  │    Branch B: quiz_result = "builder"                        │
  │      → Add Tag: quiz-builder                                │
  │      → [Email steps: 5 emails for builder sequence]         │
  │    Branch C: quiz_result = "operator"                       │
  │      → Add Tag: quiz-operator                               │
  │      → [Email steps: 5 emails for operator sequence]        │
  │    Branch D: quiz_result = "scaler"                         │
  │      → Add Tag: quiz-scaler                                 │
  │      → [Email steps: 5 emails for scaler sequence]          │
  │                                                             │
  │  EMAIL STEP DELAYS:                                         │
  │    Email 1 (Day 0): send immediately                        │
  │    Email 2 (Day 1): wait 1 day, then send                   │
  │    Email 3 (Day 3): wait 2 days, then send                  │
  │    Email 4 (Day 5): wait 2 days, then send                  │
  │    Email 5 (Day 7): wait 2 days, then send                  │
  │                                                             │
  │  Publish when complete.                                     │
  └─────────────────────────────────────────────────────────────┘

  Template IDs created above → use when setting up email steps in the workflow.
""")

# ─── STEP 5: FASTPAYDIRECT CHECKLIST ──────────────────────────────────────────
step("STEP 4 — FastPayDirect Redirect Checklist")

THANK_YOU = "https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html"
FPD_LINKS = [
    ("69ef5c807dd3512d9207b2a2", "$7",   f"{THANK_YOU}?tier=7"),
    ("69ef5e77557558e89e524ca3", "$17",  f"{THANK_YOU}?tier=17"),
    ("69ef5ed97dd3512d9207b2a6", "$27",  f"{THANK_YOU}?tier=27"),
    ("69ef5fc0557558e89e524ca5", "$67",  f"{THANK_YOU}?tier=67"),
    ("69fe563e34d67b041e7e8747", "$97",  f"{THANK_YOU}?tier=97"),
    ("69ef60c87dd3512d9207b2ac", "$497", f"{THANK_YOU}?tier=497"),
]
print()
for link_id, amount, redirect in FPD_LINKS:
    print(f"  {amount} → {link_id}")
    print(f"       Redirect URL: {redirect}")
    print()

# ─── SUMMARY ──────────────────────────────────────────────────────────────────
step("DEPLOYMENT SUMMARY")
print(f"""
  Custom field (quiz_result): {"✅ Created/exists" if quiz_field_id else "⚠️  Manual setup needed"}

  Email templates created:
""")
for persona, tpls in template_ids.items():
    created = [t for t in tpls if t["id"]]
    print(f"  {persona}: {len(created)}/{len(tpls)} templates created")

print("""
  Workflow: ⏳ Manual setup required in GHL UI (see blueprint above)
  FastPayDirect: ⏳ Manual redirect config required (see checklist above)

  NEXT STEPS:
  1. Copy the template IDs printed above
  2. Go to GHL → Automation → Workflows → Create Workflow
  3. Follow the blueprint to add email steps (use template IDs)
  4. Log into FastPayDirect and set the redirect URLs
  5. Test: take quiz as "seedling" → verify contact + tag + email in GHL

  Full email copy: docs/soul-prosperity-steps-1-3-comet-plan.md
""")
