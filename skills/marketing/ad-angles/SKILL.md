---
name: ad-angles
description: Generate distinct advertising angles from one offer, each mapped to a buyer awareness stage, so you can test messages instead of guessing. Use when the user needs fresh ad concepts for paid social or search.
metadata:
  category: marketing
  model: local-first
---

# Ad Angles

## When to use this

The user has one offer and needs several genuinely different ways to pitch it,
not five rewrites of the same line. This skill produces angles tied to where
the buyer is, so you can test the message before you spend on the media.

## Inputs

- The offer and its single biggest benefit.
- The audience and the pain that brings them to buy.
- The platform: search, paid social, or video. It shapes length and hook.

## Steps

1. List the buyer's core motivations: the pain, the desire, the fear, the
   identity they want.
2. Generate one angle per motivation. Each angle is a distinct claim, not a
   reworded version of the last.
3. Map each angle to an awareness stage (unaware, problem-aware, solution-aware,
   product-aware) using [references/angle-framework.md](references/angle-framework.md).
4. For each angle, write a hook line and the promise it makes.
5. Mark which two to test first and why.

## Model

Default: local Ollama (`llama3.1:8b`). Plenty for short hooks and angles.
Cheap cloud fallback: a hosted small model when you want a wider spread of
ideas in one pass.

## Output

A table of angles: motivation, awareness stage, hook, promise. This skill
writes concepts. It does not buy media or build the creative.
