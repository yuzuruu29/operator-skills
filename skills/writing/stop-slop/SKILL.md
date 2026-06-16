---
name: stop-slop
description: Remove predictable AI writing patterns from prose before it ships. Use when drafting, editing, or reviewing any text that must not read as machine-generated. Catches inflated phrasing, rule-of-three padding, hedge words, and em-dash overuse.
metadata:
  category: writing
  model: local-first
---

# Stop Slop

## When to use this

Any prose about to be published: copy, a post, an email, a paper. This skill is
the last pass that strips the patterns that make writing read as AI-generated.
Run it after the draft exists, before it ships.

## Inputs

- The draft text.

## Steps

1. Scan against the pattern list in [references/ai-tells.md](references/ai-tells.md).
2. Rewrite each hit. Do not just delete; replace with a concrete, plain version.
3. Read the result aloud in your head. If a sentence sounds like a brochure,
   cut it down.
4. Preserve the author's meaning and any deliberate stylistic choice. This is a
   slop filter, not a voice eraser.

## Model

Default: local Ollama (`llama3.1:8b`). Pattern removal is well within reach of a
small local model.
Cheap cloud fallback: not needed for this task.

## Output

The same text with AI tells removed and the meaning intact. For a deeper rewrite
toward a specific human voice, follow with
[writing/humanizer](../humanizer/SKILL.md).
