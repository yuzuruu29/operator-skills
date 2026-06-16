---
name: copywriting
description: Write conversion copy for landing pages and emails that leads with the buyer's pain and ends on one clear call to action. Use when the user needs a headline, hero section, email, or sales page and wants it to read like a person wrote it.
metadata:
  category: marketing
  model: local-first
---

# Copywriting

## When to use this

The user wants copy that converts: a landing hero, an email, a sales section.
Reach for this when the draft needs to lead with the reader's problem, not the
product's feature list.

## Inputs

Ask for these before writing. If the user skips one, infer it and state your
assumption.

- The offer: what it is, what it costs.
- The reader: who they are and the pain that made them search.
- The one action you want them to take.
- One proof point: a result, a number, a named client.

## Steps

1. Write the pain first. Open on the reader's problem in their words, not a
   greeting or a brand statement.
2. Bridge to the offer as the resolution. Tie every feature to an outcome.
3. State one call to action. Cut the second one.
4. Run the draft through the rules in [references/conversion-copy.md](references/conversion-copy.md).
5. Hand the result to [writing/stop-slop](../../writing/stop-slop/SKILL.md) and
   [writing/humanizer](../../writing/humanizer/SKILL.md) before shipping.

## Model

Default: local Ollama (`llama3.1:8b` is enough for short-form copy).
Cheap cloud fallback: a small hosted model when you need a long sales page or
a sharper voice match. Switch only for the final polish pass.

## Output

Ready-to-paste copy plus two headline alternates. This skill does not run A/B
tests or place ads. It writes the words.
