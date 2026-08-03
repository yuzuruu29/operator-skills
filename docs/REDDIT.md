# Reddit post drafts

Two versions. Pick the subreddit, paste the matching body. Reddit renders
Markdown, so the formatting below works as-is. Read each sub's self-promotion
rule before posting and flair it as a project or "I made this" where required.

Written for an international audience: plain English, few idioms, currency and
language both configurable. Most of r/LocalLLaMA reads English as a second
language, so the copy stays simple on purpose.

---

## Primary: r/LocalLLaMA

**Title:**
I moved my freelance back-office onto local models (invoicing, P&L, copywriting). Open-sourced the skills.

**Body:**

I work for myself, so I am also the bookkeeper, the marketer, and the support
desk. The client work is fine. The repeat admin is the tiring part: the same
invoice rebuilt, the same proposal rewritten, the same "did I make any money
this month" question at month end.

Most of that used to run through a cloud API, and the small charges added up on
busy weeks. So I rebuilt the jobs as agent skills that use a local model through
Ollama by default, and put them in one repo. Fifteen of them, grouped by role:
marketing, content, ops, research, writing, product, media, and a router.

Two design choices that matter for this sub:

**Local first, with a real fallback.** Every skill that calls a model uses a
local one first (`llama3.1:8b` is enough for most of it). Each skill also names
a cheap cloud fallback for the rare job that needs more, and a router skill
makes that choice for you: try local, move up only when the task needs it
(vision, large context, or output that misses the bar). Most weeks, nothing
leaves your machine.

**The model does not do the math.** Invoicing and the profit-and-loss tracker
use the model to read your request, then pass the numbers to a small Python
script. The script does the arithmetic, so totals and due dates are always
correct. Currency is a setting, so it works the same in any country:

```
> "Invoice Acme: 8 hours of copywriting at 1500 per hour, net 15 days."

# the script totals it (currency is configurable):
Total due: 12,000.00   Due: 2026-07-01
```

**It speaks your language.** Local models are multilingual, so you can prompt in
your own language and the skill follows. A few that work today:

```
English:  "Invoice Acme for 8 hours at 1500, net 15."
Spanish:  "Hazme una factura para Acme, 8 horas a 1500, vence en 15 dias."
Filipino: "Gawan mo ng invoice si Acme, 8 oras at 1500 kada oras, net 15."
```

A few of the skills:

- ops/invoicing and ops/financial-tracker: plain text to a totaled invoice;
  a transactions CSV to a monthly profit-and-loss with a runway estimate.
- ai-routing/frugal-rerouter: the local-first routing policy as a short script
  you can read and adjust for your own hardware.
- writing/stop-slop and writing/humanizer: remove the AI tells from a draft
  before you publish it.
- marketing/copywriting, seo-audit, cro-teardown, ad-angles.

Honesty, because I would want it:

- These draft, audit, and calculate. They do not send your email or run your
  ads. Each skill states clearly what it does not do.
- I have not measured "saves X hours." I built these for myself and they
  removed real friction. Your results depend on your model and your work.
- Every skill passes a validator in CI on each push (frontmatter, no hardcoded
  paths, scripts reviewed). If it is in the repo, it is clean.

MIT licensed. Take the skills you want and ignore the rest. To be clear: I made
it, it is free, there is nothing to buy.

Repo: https://github.com/yuzuruu29/operator-skills

Two questions I would like input on: which local model you would use for the
"high reasoning" tier on a 24GB or 32GB machine, and which admin job you would
automate next. I will fold good answers back into the repo.

---

## Variant: r/freelance or r/SideProject

**Title:**
I open-sourced the 15 skills I use to run my one-person business (free, runs on a local model)

**Body:**

I freelance on my own. Half my week used to go to admin: invoicing, onboarding a
new client, rewriting the same copy, checking whether the month was profitable.

I turned each of those into an agent skill and put them in a free repo. The ones
that help most on day one:

- **invoicing**: "Invoice Acme, 8 hours at 1500, net 15" becomes a clean,
  totaled invoice with a real due date. The math runs in a script, so it is
  always correct. Currency is a setting, so it works in any country.
- **client-onboarding**: a new-client kit (welcome note, intake questions,
  kickoff agenda) from a one-line brief.
- **financial-tracker**: a transactions CSV becomes a monthly profit-and-loss
  with a simple runway estimate.
- **copywriting / humanizer**: write page and email copy, then remove the AI
  tells so it reads like a person wrote it.

It uses a local model by default (through Ollama), so a busy week does not turn
into a cloud bill. Each skill names a cheap cloud fallback for jobs that need
more. The models are multilingual, so you can prompt in your own language.

Honest notes: these draft and calculate, they do not send your emails or place
your ads, and I have not measured "saves X hours." They removed real friction
for me. MIT licensed, nothing to buy, I made it.

Repo: https://github.com/yuzuruu29/operator-skills

What is the one piece of admin you would hand off first? That is probably the
next skill.

---

## Posting notes

- Lead with the local-model angle on r/LocalLLaMA, the time-saved angle on
  r/freelance. Same repo, different pain.
- Keep sentences short. Many readers use English as a second language.
- Avoid country-specific idioms and slang. State the value plainly.
- Currency in examples is configurable; never imply the tool is for one country.
- Disclose that you made it, inside the post. Reddit forgives upfront
  self-promotion and punishes the hidden kind.
- Reply to early comments with the real command and output, not screenshots.
- No star counts, no "trending," no "awesome." The working skills are the pitch.
- Backup subs if the first run is quiet: r/selfhosted, r/Entrepreneur,
  r/ClaudeAI, r/artificial.
