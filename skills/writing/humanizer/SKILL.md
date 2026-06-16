---
name: humanizer
description: Rewrite a draft so it reads like a specific person wrote it, matching their rhythm, vocabulary, and directness instead of generic AI cadence. Use when text must sound human and on-voice, not just clean. Pairs with stop-slop.
metadata:
  category: writing
  model: local-first
---

# Humanizer

## When to use this

The draft is clean but flat: technically fine, recognizably machine. This skill
rewrites it toward a real human voice with rhythm, plain words, and the small
imperfections that make writing sound like a person.

## Inputs

- The draft.
- A voice sample if available: two or three paragraphs the person actually
  wrote. With a sample, the rewrite matches their cadence. Without one, it
  defaults to plain, direct, conversational.

## Steps

1. If given a sample, extract its traits: sentence length variety, vocabulary
   level, how direct it is, whether it uses contractions and asides.
2. Rewrite the draft against [references/voice-moves.md](references/voice-moves.md).
3. Vary sentence length. Machine prose runs even; human prose surges and pauses.
4. Keep the meaning exact. Voice changes, facts do not.
5. Run [writing/stop-slop](../stop-slop/SKILL.md) first if the draft still has
   obvious AI tells. Humanizer assumes the slop is already gone.

## Model

Default: local Ollama (`llama3.1:8b`).
Cheap cloud fallback: a hosted small model when matching a distinctive voice
from a sample, where a stronger model holds the style more consistently.

## Output

The rewritten draft in a human voice, meaning preserved. This skill rewrites
tone and rhythm. It does not change facts or invent details.
