---
name: repurpose
description: Turn one source asset (a post, video transcript, or article) into platform-native content for X, LinkedIn, a newsletter, and short video, without copy-pasting the same text everywhere. Use when the user wants to get more reach from work they already did.
metadata:
  category: content
  model: local-first
---

# Repurpose

## When to use this

The user made one good thing and wants it working on every channel. This skill
adapts the core idea to each platform's native shape. It does not post the same
block of text in four places.

## Inputs

- The source asset: an article, a transcript, a long post, or a set of notes.
- The channels to target. Default: X thread, LinkedIn post, newsletter blurb,
  short-video script.
- The one takeaway the audience should keep.

## Steps

1. Extract the core argument and the three strongest supporting points.
2. For each channel, rebuild the idea in that channel's form using
   [references/platform-shapes.md](references/platform-shapes.md). Different
   hook, different length, different rhythm.
3. Keep the takeaway identical across channels. Change the delivery, not the point.
4. Add one channel-appropriate call to action per piece.
5. Run each piece through [writing/stop-slop](../../writing/stop-slop/SKILL.md).

## Model

Default: local Ollama (`llama3.1:8b`). Adapting existing material is light work
for a local model.
Cheap cloud fallback: a hosted small model when the source is long and you want
sharper threading.

## Output

One file per channel, each native to its platform. This skill writes the
content. It does not schedule or publish.
