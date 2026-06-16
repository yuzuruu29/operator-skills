---
name: paper-writer
description: Structure and draft a technical paper, whitepaper, or in-depth case study from rough notes and findings. Use when the user has results or an argument and needs a credible, well-organized long-form document with citations.
metadata:
  category: research
  model: local-first
---

# Paper Writer

## When to use this

The user has findings, an argument, or a method and needs it written up as a
serious document: a whitepaper, a technical report, a case study. This skill
imposes structure first, then drafts section by section so the argument holds.

## Inputs

- The core claim or finding in one sentence.
- The audience and what they should do or believe after reading.
- Raw material: notes, data, sources, prior drafts.

## Steps

1. Lock the thesis. One sentence the whole paper defends.
2. Build the outline from [references/paper-structure.md](references/paper-structure.md).
   Approve the outline before drafting.
3. Draft one section at a time. Each section makes one point and supports it.
4. Keep every claim sourced. Mark unsupported claims as `[needs citation]`
   rather than inventing a reference.
5. Write the abstract last, once the paper exists. Then run the prose through
   [writing/stop-slop](../../writing/stop-slop/SKILL.md).

## Model

Default: local Ollama. Use a larger local model (`llama3.1:70b` if your machine
runs it) for tighter reasoning on long sections.
Cheap cloud fallback: a hosted mid-size model for the final coherence pass on a
long paper, where holding the whole argument in context helps.

## Output

A structured draft with a real outline, sourced claims, and flagged gaps. This
skill writes and organizes. It does not invent data or fabricate citations.
