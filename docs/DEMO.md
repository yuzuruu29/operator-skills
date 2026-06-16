# 60-second demo script

A single take. One terminal, one agent, no cuts longer than a breath. The point
to land: real work, done locally, for free.

## Setup (before recording)

- Terminal open in a sample client folder.
- An agent with the `ops/invoicing` and `ops/financial-tracker` skills installed.
- Ollama running a local model. No cloud key in the environment, on purpose.

## Beat sheet

**0:00 to 0:06 — The hook (on screen, no voiceover yet)**
Title card: "I run my one-person business on these skills. Local model. No API bill."

**0:06 to 0:20 — Invoice from one sentence**
Type to the agent:
> "Invoice Acme Coffee for 8 hours of landing page copy at PHP 1,500 and one ad set at PHP 3,000, net 15."

Show the agent invoke `ops/invoicing`, run the script, and print `INVOICE.md`
with the correct total (PHP 15,000) and a due date 15 days out. Pause on the total.

Voiceover: "Plain English in. A correct, totaled invoice out. The math is a
script, so it is never wrong."

**0:20 to 0:38 — Did I make money this month**
Type:
> "Did I make money the last two months? Here's my transactions CSV."

Show `ops/financial-tracker` run `pnl.py`, print the per-month profit table, the
top expense categories, and a runway line.

Voiceover: "Same idea. The model reads my request, a script does the numbers. I
get a straight answer without opening a spreadsheet."

**0:38 to 0:52 — The local-first reveal**
Cut to the environment: no API key set. Run the router:
> `python route.py --complexity medium --context-tokens 4000`

Show it return `local-small / Ollama llama3.1:8b / free to run`.

Voiceover: "All of this ran on a model on my laptop. A busy week does not turn
into a surprise bill. When a job actually needs more, the router says so."

**0:52 to 1:00 — The close**
Title card: "operator-skills. 15 skills, all validator-clean, MIT licensed."
Second line: "github.com/yuzuruu29/operator-skills"

Voiceover: "Free to clone. Free to run. Link below."

## Recording notes

- Keep the terminal font large. People watch this on a phone.
- Do not speed up the script runs. They are fast enough, and real speed builds trust.
- No background music with a drop. This is a tool demo, not a trailer.
