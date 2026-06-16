---
name: geo-optimizer
description: Shape content so AI answer engines cite it. GEO is Generative Engine Optimization, the practice of getting quoted by tools like ChatGPT, Perplexity, and Google AI Overviews. Use when the user wants their page to be the source an AI answer pulls from.
metadata:
  category: content
  model: local-first
---

# GEO Optimizer

## When to use this

Search is shifting from a list of links to a single synthesized answer. GEO is
Generative Engine Optimization: structuring content so an AI engine quotes you
as the source. Use this when the goal is to be cited, not just ranked.

## Inputs

- The page or draft.
- The question the audience asks an AI engine that this content should answer.

## Steps

1. Find the exact question. AI engines answer questions, so the content must
   map to one.
2. Restructure against [references/geo-tactics.md](references/geo-tactics.md):
   a direct answer up top, then the support.
3. Add quotable units: a one-sentence definition, a clear stat with its source,
   a short numbered process. Engines lift self-contained chunks.
4. Add the signals engines trust: a named author, a date, cited sources,
   and structured data where it fits.
5. Check that any single paragraph could be quoted on its own and still be true
   and clear.

## Model

Default: local Ollama (`llama3.1:8b`).
Cheap cloud fallback: a hosted small model for long pages that exceed local context.

## Output

A restructured draft built to be cited, with a list of the quotable units you
added. This skill prepares content. It cannot guarantee any engine cites it.
