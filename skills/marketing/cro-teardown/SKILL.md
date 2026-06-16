---
name: cro-teardown
description: Tear down a landing or checkout page for conversion friction and return fixes ranked by likely lift. Use when a page gets traffic but few conversions. CRO is conversion rate optimization.
metadata:
  category: marketing
  model: local-first
---

# CRO Teardown

## When to use this

Traffic arrives, few convert. This skill walks the page the way a hesitant
buyer would and names every point of friction, doubt, or distraction, ranked
by how much fixing it is likely to move the rate.

## Inputs

- The page: URL or HTML, plus a screenshot if available.
- The one conversion goal: signup, purchase, book a call.
- Any known numbers: visits and conversions, so estimates stay grounded.

## Steps

1. State the single goal of the page. Anything that does not serve it is suspect.
2. Walk the page top to bottom against [references/friction-points.md](references/friction-points.md).
3. For each issue, write the buyer's silent objection and the fix.
4. Rank fixes by likely lift and effort. Lead with high-lift, low-effort.
5. Propose one clear test per top fix. One variable each.

## Model

Default: local Ollama (`llama3.1:8b`). A vision-capable local model if you pass
a screenshot.
Cheap cloud fallback: a hosted multimodal model when the layout matters and you
need it read from the image precisely.

## Output

A ranked teardown: objection, fix, suggested test. This skill does not
implement changes or run the experiments.
