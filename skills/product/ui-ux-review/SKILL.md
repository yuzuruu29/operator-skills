---
name: ui-ux-review
description: Run a heuristic UI and UX review of a screen or flow and return concrete, ranked fixes. Use when the user has a design or a built screen and wants to know what is confusing or off before they ship. UI is user interface, UX is user experience.
metadata:
  category: product
  model: local-first
---

# UI/UX Review

## When to use this

The user has a screen, a flow, or a screenshot and wants a sober second opinion
before shipping. This skill applies established usability heuristics and returns
specific fixes ranked by how much they hurt the user, not by taste.

## Inputs

- The screen: a screenshot, a URL, or a description of the flow.
- The user's goal on this screen: the one thing they came to do.

## Steps

1. State the screen's primary job. Every element either serves it or competes
   with it.
2. Review against the heuristics in [references/usability-heuristics.md](references/usability-heuristics.md).
3. For each issue, write what the user feels, the heuristic it breaks, and the
   fix. Be concrete: name the element and the change.
4. Rank fixes by user impact: blockers first, then friction, then polish.

## Model

Default: a vision-capable local model (for example `llava` on Ollama) when given
a screenshot; `llama3.1:8b` when given a text description or URL content.
Cheap cloud fallback: a hosted multimodal model when the layout is subtle and
must be read precisely from the image.

## Output

A ranked list of fixes: feeling, heuristic, change. This skill reviews. It does
not redesign or write the code.
