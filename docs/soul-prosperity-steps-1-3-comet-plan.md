# Soul Prosperity Steps 1–3: Complete Deployment Plan

**GHL Location ID:** gbUy4Z0Ug5dziTftbJNP  
**Quiz webhook:** https://services.leadconnectorhq.com/hooks/ucphPUkSafuQF0ZCZh1T/webhook-trigger/54531478-e2bc-406b-9500-35242e28e4ff  
**Email sender:** terrance@inspirebuildmotivate.com  
**Email schedule:** Days 0, 1, 3, 5, 7

---

## STEP 3 — FastPayDirect Redirect URLs

Log into FastPayDirect → Payment Links → configure each link's success/redirect URL:

| Link ID | Amount | Redirect URL |
|---------|--------|--------------|
| 69ef5c807dd3512d9207b2a2 | $7 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=7 |
| 69ef5e77557558e89e524ca3 | $17 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=17 |
| 69ef5ed97dd3512d9207b2a6 | $27 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=27 |
| 69ef5fc0557558e89e524ca5 | $67 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=67 |
| 69fe563e34d67b041e7e8747 | $97 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=97 |
| 69ef60c87dd3512d9207b2ac | $497 | https://gmoney0112-create.github.io/soul-prosperity-quiz-all-in-one/thank-you.html?tier=497 |

---

## STEP 2 — GHL Workflow: "Soul Prosperity — Quiz Funnel Lead Router"

### Trigger
- **Type:** Inbound Webhook  
- **URL:** (use the location's auto-generated webhook trigger URL)

### Workflow Steps

1. **Create/Update Contact**
   - Map `firstName` → First Name
   - Map `email` → Email
   - Map `source` → Lead Source

2. **Set Custom Field: quiz_result**
   - Field name: `quiz_result` (custom field, type: Text)
   - Value: `{{quiz_result}}` from webhook payload
   - Only run when stage = `result`

3. **If/Else Branch — Route by quiz_result**
   - Branch A: `quiz_result` equals `seedling` → add tag `quiz-seedling` → enroll in "SP — Kingdom Seedling"
   - Branch B: `quiz_result` equals `builder` → add tag `quiz-builder` → enroll in "SP — Grinding Builder"
   - Branch C: `quiz_result` equals `operator` → add tag `quiz-operator` → enroll in "SP — Kingdom Operator"
   - Branch D: `quiz_result` equals `scaler` → add tag `quiz-scaler` → enroll in "SP — Kingdom Scaler"

4. **Publish workflow** when all branches are wired to sequences.

### Test Submission
Send this JSON to the webhook to test:
```json
{
  "firstName": "TestSeedling",
  "email": "test+seedling-june17@soulprosperity.com",
  "quizResult": "seedling",
  "stage": "result",
  "source": "soul-prosperity-quiz-all-in-one"
}
```
Verify: contact created, `quiz_result` field = seedling, tag = quiz-seedling, enrolled in "SP — Kingdom Seedling" sequence.

---

## STEP 1 — GHL Email Sequences (All 4 Personas)

Create each sequence in GHL → Marketing → Email Campaigns → Sequences.

---

## SEQUENCE 1: SP — Kingdom Seedling
**Persona:** The Overthinker (quiz_result = seedling)  
**Primary offer:** How to Write a 40-Page eBook — $7  
**Checkout URL:** https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2

---

### Email 1 — Day 0 (immediate)
**Subject:** [{{contact.first_name}}] Your quiz result — here's what it means

Hey {{contact.first_name}},

You just took the Soul Prosperity quiz and your result came back: **The Overthinker.**

That's not a dig. That's a diagnosis.

You have real ideas. Real experiences that could genuinely help people. But somewhere between the idea and the first sentence, something stops you. You get in your own head. You start waiting to feel ready, qualified, or inspired enough.

Here's the thing nobody tells you: that wait is the block.

Not your lack of talent. Not your schedule. The wait.

Habakkuk 2:2 says *"Write the vision and make it plain."* Notice it didn't say "only if you feel ready."

I built my first eBook in 7 days. I wasn't ready. I didn't feel qualified. I just started. And that PDF has generated income every month since.

Your starter resource is a $7 download called **"How to Write a 40-Page eBook (Even If You've Never Written a Grocery List)"** — the exact framework I used.

👉 **Grab it here: https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2**

More coming tomorrow.

— Terrance Gee  
Soul Prosperity

---

### Email 2 — Day 1
**Subject:** You're waiting for permission you already have

{{contact.first_name}},

I want to be honest with you about something.

Most people who take this quiz don't do anything with the result. They read it, say "yep, that's me," and go back to the exact same loop they've been stuck in.

I don't want that to be you.

Because here's what I know about overthinkers: the problem isn't that you don't know what to write. It's that you're trying to build the whole house before you pour the foundation.

**The fix is simpler than you think:**

Open a blank document right now. Write 12 chapter titles — not perfect ones, just 12 topics you could write about. That's your book on a single page. One page. That's all you need to start.

From there, you write how you talk. You don't try to sound like an author. You write like you're explaining something to a friend across the table. That's what converts.

That's the system I walk you through in the eBook. Step by step. No overwhelm.

**$7. Instant download. Start today:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2

The only way out of the overthinking loop is through the first sentence.

Go write it.

— Terrance

---

### Email 3 — Day 3
**Subject:** The real reason you haven't started yet

{{contact.first_name}},

Can I tell you something that took me years to figure out?

Overthinking isn't a personality trait. It's a fear response. And it's usually protecting one of three things:

1. Fear that your story isn't good enough
2. Fear that you'll put yourself out there and nobody will care
3. Fear that you'll finally commit and then fail

The problem is — none of those fears go away by waiting. They only get louder.

The thing that silences them? The first draft. The messy, imperfect, 40-page document that nobody else has to see until you're ready.

Here's what I know: **you are more qualified than you think.** Your story didn't break you. It built you. And somebody out there is waiting on the exact version of that story that only you can tell.

The eBook framework I use starts on page one and walks you through every step until you've got 40 pages and a published product. No fluff. No filler. Just the system.

**$7. Today only at this price:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2

— Terrance

---

### Email 4 — Day 5
**Subject:** What happens after you write the first page

{{contact.first_name}},

Here's something they don't tell you about writing your first eBook:

The hardest part isn't the middle. It isn't even the ending.

It's the first page.

Once you get through the first page — even if it's rough, even if you throw it out — something shifts. The fear doesn't disappear, but it shrinks. You realize you can do this.

After that, it's just a system. Story → Lesson → Faith Factor → Action Step. Repeat 12 times. That's your book.

I've watched blue-collar believers — plumbers, construction workers, HVAC techs, truck drivers — write and publish real books using this exact framework. None of them felt ready. All of them are glad they did it.

Your first eBook doesn't have to be your best eBook. It just has to exist.

**Grab the framework for $7:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2

30-day money-back guarantee. No risk.

— Terrance

---

### Email 5 — Day 7
**Subject:** Last call — one thing I want you to know

{{contact.first_name}},

I've sent you a few emails this week. I don't want to keep filling your inbox if this isn't for you.

But before I pull back, I want to say one thing:

**Your story matters.**

I don't say that to be nice. I say it because I've watched what happens when someone finally gets out of their own head and just writes the thing. Not perfectly. Not with all the confidence in the world. Just honestly.

People read it. People share it. People message to say "I needed this."

That's what's waiting on the other side of that first page.

If you're ready to finally write yours:  
👉 https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2

If not, no worries. You're always welcome back when the time is right.

Write the vision. Make it plain.

— Terrance Gee  
Soul Prosperity

---

---

## SEQUENCE 2: SP — Grinding Builder
**Persona:** The Story Holder (quiz_result = builder)  
**Primary offer:** eBook + Audiobook Bundle — $17  
**Checkout URL:** https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

---

### Email 1 — Day 0 (immediate)
**Subject:** [{{contact.first_name}}] Your result: The Story Holder

Hey {{contact.first_name}},

Your Soul Prosperity quiz result: **The Story Holder.**

You've been through real things. Seasons that would have broken most people. And somewhere in the back of your mind, you know your story has value — but you've been holding it in.

Not because you don't have something to say. Because you don't feel qualified enough to say it.

Revelation 12:11 says *"They overcame by the word of their testimony."*

Your testimony is your product. The things you survived, the lessons you learned, the faith that kept you going — that's what someone else needs to read right now.

I built the eBook + Audiobook Bundle specifically for people at your stage. The eBook gives you the framework. The audiobook means you can absorb it in the truck, on the job, between calls — without carving out extra time.

**$17. Instant access to both:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

More tomorrow.

— Terrance  
Soul Prosperity

---

### Email 2 — Day 1
**Subject:** You are qualified. Here's why.

{{contact.first_name}},

The #1 thing I hear from Story Holders is: "I don't feel qualified to write about this."

Let me ask you something.

Did you live through what you went through? Did you survive it, learn from it, come out the other side? Then you're qualified. Not because you have a degree or a certification. Because you have a testimony that somebody else needs.

Credentials don't make the story powerful. **Honesty does.**

The most effective eBooks I've read weren't written by experts with 10 letters after their name. They were written by real people, saying real things, about what actually happened to them.

That's exactly what you have. You just haven't packaged it yet.

The eBook + Audiobook Bundle walks you through how to take your raw story and structure it into a product people will pay for. The audiobook means you don't have to find extra reading time — absorb it while you're already working.

**Grab both for $17:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

Your story is worth more than you're giving it credit for.

— Terrance

---

### Email 3 — Day 3
**Subject:** The one person your story was made for

{{contact.first_name}},

Here's the writing secret that changed everything for me:

**Stop writing for everyone. Write for one person.**

When you try to reach everybody, you connect with nobody. But when you picture one specific person — the exact version of yourself 3 years ago, or the person in your neighborhood who's going through exactly what you went through — and you write directly to them, everything changes.

The writing gets more honest. More specific. More powerful.

That one person is the reason your story needs to be published. They're out there right now, looking for exactly what you've been through and what you learned on the other side.

The eBook + Audiobook Bundle teaches you how to find that one person and write directly to them — using your testimony as the framework.

**$17. Your story, packaged into a product:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

— Terrance

---

### Email 4 — Day 5
**Subject:** The messy first draft is the point

{{contact.first_name}},

I want to clear up a myth about writing a book:

**The first draft is supposed to be bad.**

Every author you've ever read — every person who's written a book you loved — submitted a terrible first draft. The difference between people who publish and people who don't isn't talent. It's willingness to write the messy version anyway.

The edit is where it becomes good. But you can't edit a blank page.

Your assignment for today: open a blank doc and write one chapter. Any chapter. Pick the story that's sitting right on top of your mind and just write it. Don't edit. Don't reread. Just write.

Then come back and do it again tomorrow.

The eBook + Audiobook Bundle gives you the structure (Story → Lesson → Faith Factor → Action Step) so you're never staring at a blank page wondering what to say next.

**$17. Start the first draft today:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

— Terrance

---

### Email 5 — Day 7
**Subject:** This is the last one (for now)

{{contact.first_name}},

This is my last email for a while on this topic. I don't want to be in your inbox if you're not ready.

But I want to leave you with this:

The blue-collar believers who are building Kingdom businesses — the ones generating real income from their story — they all had one thing in common. At some point, they decided they were done waiting to feel ready.

They picked up the pen. Or opened the laptop. And started.

The framework exists. The system exists. All you need to do is use it.

**The eBook + Audiobook Bundle — $17:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3

30-day money-back guarantee. Zero risk.

When you're ready, I'm here.

— Terrance Gee  
Soul Prosperity

---

---

## SEQUENCE 3: SP — Kingdom Operator
**Persona:** The Inconsistent Starter (quiz_result = operator)  
**Primary offer:** Online Course Bundle — $67  
**Checkout URL:** https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

---

### Email 1 — Day 0 (immediate)
**Subject:** [{{contact.first_name}}] Your result: The Inconsistent Starter

Hey {{contact.first_name}},

Quiz result: **The Inconsistent Starter.**

You've started. Maybe more than once. There's a Google Doc somewhere with the beginning of your book. A notes app full of chapter ideas. Maybe even a few pages of writing from six months ago.

But life keeps interrupting. And you keep restarting.

Here's the truth: **the problem isn't motivation. It's the system.**

Specifically — you don't have a system that works around your real life as a blue-collar business owner. A life with job sites, early mornings, and zero margin for error.

The Online Course Bundle was built for exactly where you are. Full eBook + audiobook + paperback + the Modern eBook Blueprint Mastery video course. A complete system with a 30-day implementation roadmap.

**$67. Lifetime access:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

More coming tomorrow.

— Terrance  
Soul Prosperity

---

### Email 2 — Day 1
**Subject:** 20 minutes. That's the whole system.

{{contact.first_name}},

Here's the thing about being an Inconsistent Starter: you're not lazy. You're just trying to do it wrong.

You're trying to find big blocks of time — 2, 3, 4 hours — to sit down and write. And on the days when those blocks don't appear (which is most days), nothing happens.

The fix: **20-minute daily sessions.**

Same time every day. I write at 5am, before the job site calls start. Some guys do it at lunch. Some do it after the kids go to bed. Doesn't matter when. What matters is every day.

20 minutes × 7 days = a complete first draft.

Here's the other thing: you stop restarting. Pick up wherever you left off — even if it's been weeks. The chapters don't care about the gap. Neither does your reader.

The Modern eBook Blueprint Mastery course inside the bundle walks you through a 30-day implementation roadmap. Day by day. No guessing.

**$67. Stop restarting. Start finishing:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

— Terrance

---

### Email 3 — Day 3
**Subject:** The architecture your business needs

{{contact.first_name}},

Proverbs 16:3: *"Commit your work to the LORD, and your plans will be established."*

You've committed the hustle. You've put in the hours. You've proven the work ethic.

Now it's time to commit the architecture.

What does that mean? It means building systems that run under order — not just under your energy. Because right now, every time life interrupts, the whole thing stalls. Not because you're weak. Because you don't have a system that holds when you can't.

Kingdom Systems aren't just efficient. They're obedient.

The Online Course Bundle teaches you how to build the complete system: write it, publish it, market it, automate it. So that even on the weeks when the job site eats everything, the machine keeps moving.

**$67. Build the system, not just the hustle:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

— Terrance

---

### Email 4 — Day 5
**Subject:** What your inconsistency is actually telling you

{{contact.first_name}},

I've worked with enough builders to recognize the pattern:

Inconsistency isn't about willpower. It's about **not having a system that fits your real constraints.**

Think about it: you're consistent at showing up to your job. Consistent at feeding your family. Consistent at your faith practices. You're not an inconsistent person — you're a person trying to use a system that wasn't built for your life.

A 20-minute daily writing habit, a chapter-by-chapter template, and a 30-day roadmap? That fits your real life. It's not inspiration-dependent. It doesn't require 3-hour windows. It just requires showing up every day for 20 minutes.

That's the system inside the Online Course Bundle.

**Proverbs 21:5 — the plans of the diligent lead to abundance.**

**$67. The plan that fits your real life:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

— Terrance

---

### Email 5 — Day 7
**Subject:** One more thing before I go quiet

{{contact.first_name}},

Last email for a while.

I want to give you one assignment before I let this go:

**Tell one person your book deadline.**

Pick a date 30 days from today. Write it on a piece of paper. Tell your wife, your business partner, your accountability buddy — whoever — and say: "I'm publishing my eBook on [date]."

That's it. Don't write another word. Just make the public commitment.

Because Proverbs 21:5 says the plans of the diligent lead to abundance — but a plan nobody knows about is easy to abandon. A plan somebody else knows about has a different kind of weight.

When you're ready for the system that makes that deadline achievable:

**$67. Online Course Bundle — the complete system:**  
👉 https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5

Lifetime access. 30-day money-back guarantee.

You've started before. This time, finish it.

— Terrance Gee  
Soul Prosperity

---

---

## SEQUENCE 4: SP — Kingdom Scaler
**Persona:** The Ready Builder (quiz_result = scaler)  
**Primary offer:** Money Masters Academy — Free 7-Day Trial  
**Checkout URL:** https://skool.com/money-masters-academy-5443/about

---

### Email 1 — Day 0 (immediate)
**Subject:** [{{contact.first_name}}] Your result: The Ready Builder

Hey {{contact.first_name}},

Quiz result: **The Ready Builder.**

You have the story. You have the confidence. You have the drive. What you need now is the complete system and a community of builders doing the same thing at your level.

Here's what I see happening with scalers: you've outgrown your current environment. The people around you don't understand why you're trying to build something. You're grinding in isolation and it's slowing you down.

That changes today.

**Money Masters Academy** is a private community of blue-collar Christian business owners at your exact level — people who are building Kingdom businesses, writing books, and creating automated income alongside their trades. Live monthly coaching calls with me. Full Kingdom Systems curriculum included.

**7-day free trial. No credit card required:**  
👉 https://skool.com/money-masters-academy-5443/about

More tomorrow.

— Terrance  
Soul Prosperity

---

### Email 2 — Day 1
**Subject:** The ceiling you've hit and why it's not about skill

{{contact.first_name}},

Jeremiah 29:11 — *"For I know the plans I have for you, declares the LORD, plans to prosper you and not to harm you, plans to give you a future and a hope."*

You've proven you can start. You've proven you can survive. 

The next level isn't about doing more. It's about doing it with people who challenge your thinking and share real frameworks — not inspiration content.

Here's what I know about the Ready Builder stage: the bottleneck isn't your work ethic or your ideas. It's that you're making decisions in a vacuum. You don't have anyone in your circle who's done what you're trying to do.

That's what the community fixes.

Inside Money Masters Academy you'll find builders who have already published their first book, built their first automated income stream, and are now scaling. They share what worked, what didn't, and what they'd do differently. That intel alone is worth more than any course.

**Start your free 7-day trial today:**  
👉 https://skool.com/money-masters-academy-5443/about

— Terrance

---

### Email 3 — Day 3
**Subject:** Write your 12-chapter outline today

{{contact.first_name}},

Here's your assignment. Not tomorrow. Today.

Open a blank document and write 12 chapter titles. Doesn't matter if they're perfect. Just write 12 topics you could speak on for 30 minutes each.

That's your book on one page.

When you post that outline in the Money Masters Academy community, two things happen:

1. You get real feedback from people who've been through it
2. You make a public commitment that turns intention into action

That's the Ready Builder move. Not waiting until everything's polished. Publishing the outline and going.

Jeremiah 29:11 — He has plans to prosper you. Act like it.

**Join the community and post your outline today:**  
👉 https://skool.com/money-masters-academy-5443/about

7-day free trial. Cancel anytime if it's not for you.

— Terrance

---

### Email 4 — Day 5
**Subject:** What separates people who build from people who think about building

{{contact.first_name}},

I've watched hundreds of people go through the quiz. And the ones who actually build — who write the book, launch the product, create the income — they have one thing in common:

**They do the next thing before they feel ready.**

Not the whole plan. Just the next thing.

For you, right now, the next thing is probably one of these:
- Write your 12-chapter outline
- Set a publish date and tell someone
- Join a community that holds you to it

The Ready Builder has all the raw materials. The only thing left is execution with accountability.

That's what Money Masters Academy is built for.

**7-day free trial — then $47/month:**  
👉 https://skool.com/money-masters-academy-5443/about

Annual plan available: $247/year (saves $317 vs. monthly).

— Terrance

---

### Email 5 — Day 7
**Subject:** The last thing I'll say about this

{{contact.first_name}},

Last email.

You have everything you need to do this. I genuinely mean that. You're not waiting on more knowledge, more time, or more permission. You're waiting on environment.

The right environment makes the work happen. The wrong one makes the same person sit on the same ideas indefinitely.

Money Masters Academy is the right environment. I built it specifically for people at your stage — blue-collar Christian builders who are done with the isolation loop and ready to do this alongside people who get it.

**Your free 7-day trial:**  
👉 https://skool.com/money-masters-academy-5443/about

Then $47/month. Annual plan: $247/year.

If it's not what you hoped, cancel before day 7 and you won't be charged a thing.

Your tribe is waiting.

— Terrance Gee  
Soul Prosperity

---

## QUICK REFERENCE — FastPayDirect Links

| Persona | Offer | Amount | FastPayDirect Link |
|---------|-------|--------|---------------------|
| seedling | How to Write a 40-Page eBook | $7 | https://link.fastpaydirect.com/payment-link/69ef5c807dd3512d9207b2a2 |
| builder | eBook + Audiobook Bundle | $17 | https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3 |
| operator | Online Course Bundle | $67 | https://link.fastpaydirect.com/payment-link/69ef5fc0557558e89e524ca5 |
| scaler | Money Masters Academy | Free trial | https://skool.com/money-masters-academy-5443/about |
| bump: seedling | eBook + Audiobook | $17 | https://link.fastpaydirect.com/payment-link/69ef5e77557558e89e524ca3 |
| bump: builder | Paperback Bundle | $27 | https://link.fastpaydirect.com/payment-link/69ef5ed97dd3512d9207b2a6 |
| bump: scaler | Lifetime Access | $497 | https://link.fastpaydirect.com/payment-link/69ef60c87dd3512d9207b2ac |
| upsell | AI Writing Toolkit | $97 | https://link.fastpaydirect.com/payment-link/69fe563e34d67b041e7e8747 |
