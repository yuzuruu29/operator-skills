---
name: remotion-video
description: Turn a content brief into a script and a Remotion project scaffold for a short promo or explainer video. Remotion renders video from React code, so a solo operator can produce clips without an editor. Use when the user wants a short video from a written idea.
metadata:
  category: media
  model: local-first
---

# Remotion Video

## When to use this

The user has an idea or a written post and wants a short video out of it without
opening a video editor. Remotion renders video from React code, so the whole
clip is defined in text you can version and regenerate. This skill writes the
script and scaffolds the project.

## Inputs

- The message: what the video should say, in one or two sentences.
- The length: usually 15 to 60 seconds.
- The format: vertical for social, or landscape for embeds.
- Brand basics if any: colors, a logo, a font.

## Steps

1. Write the script as timed scenes. Each scene is one idea with on-screen text
   and an optional voiceover line. Follow [references/video-brief.md](references/video-brief.md).
2. Scaffold a Remotion project the user can render:

   ```bash
   npm create video@latest
   ```

   Then map each scene to a sequence in `src/`. Keep one component per scene.
3. Set composition dimensions to the chosen format (1080x1920 vertical,
   1920x1080 landscape) and the duration to match the script.
4. Hand off with the render command: `npx remotion render`.

## Model

Default: local Ollama (`llama3.1:8b`) writes the script and component stubs.
Cheap cloud fallback: a hosted small model for a longer or more polished script.
For a voiceover track, generate audio separately; this skill produces the
visual scaffold and the script text.

## Output

A timed script plus a Remotion scaffold with one component per scene, sized and
timed. This skill sets up the project. Rendering and final media run on the
user's machine.
