# Show HN draft

## Title

Show HN: operator-skills, the skills that run my one-person business (local-model-first)

## Body

I freelance. I am also my own marketer, bookkeeper, and support desk. Most weeks
the work is fine; the overhead is what wears me down. The same proposal rewritten,
the same invoice rebuilt, the same "did I actually make money this month" dread.

So I built a set of agent skills for exactly those jobs and put them in one repo.
Fifteen of them, organized by the hat I am wearing: marketing, content, ops,
research, writing, product, media, plus a router. Each one is a `SKILL.md` an
agent loads, sometimes with a small script for the parts that have to be exact.

Two design choices I care about:

1. **Local-first.** Every skill that calls a model defaults to a local one
   through Ollama. A busy week does not become a surprise API bill. Each skill
   names a cheap cloud fallback for the rare job that needs more, and there is a
   router skill that makes that call for you: try local, escalate only on cause.

2. **The math is not the model's job.** Invoicing and the profit-and-loss
   tracker parse your plain-language request with a model, then hand the numbers
   to a deterministic script. The model never does the arithmetic, so totals and
   due dates are always right.

A few examples of what is in there:

- ops/invoicing: "Invoice Acme for 8 hours at PHP 1,500, net 15" becomes a
  totaled invoice with a real due date.
- ops/financial-tracker: a transactions CSV becomes a monthly profit-and-loss
  table with a runway estimate.
- writing/stop-slop and writing/humanizer: strip the AI tells out of any draft
  before it ships.
- marketing/copywriting, cro-teardown, seo-audit, ad-angles: the parts of
  marketing I would otherwise pay someone for.

Honesty notes, because I would want them:

- These are skills, not magic. They draft, audit, and compute. They do not send
  your emails or run your ads. Each `SKILL.md` says plainly what it does not do.
- I have not benchmarked "saves X hours". I built these for myself and they
  removed real friction. Your mileage will vary with your model and your work.
- Every skill passes a validator in CI on each push: valid frontmatter, lean
  bodies, no hardcoded paths, scripts security-reviewed. If it is in the repo,
  it is clean. That is the bar I am holding to, and the same bar in CONTRIBUTING.

MIT licensed. Clone it, take the three skills you want, ignore the rest. I would
genuinely like to hear which jobs you would automate next, and where a skill
falls short.

Repo: https://github.com/yuzuruu29/operator-skills

## Notes for posting

- No star counts, no "trending", no "awesome" framing anywhere. The value is the
  working skills, not the badge.
- Reply to early comments with the actual command and output, not screenshots.
- If asked "why not just prompt the model each time": the skills encode the
  policy (local-first), the structure (lean, progressive disclosure), and the
  scripts (correct math). That is the reuse a prompt does not give you.
