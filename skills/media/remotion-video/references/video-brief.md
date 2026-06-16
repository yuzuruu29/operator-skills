# Video brief structure

A short promo or explainer earns attention in the first two seconds and makes
one point. Structure the script as timed scenes.

## Scene template

For each scene, define:

- **Time**: start and end in seconds.
- **On-screen text**: short. One line, readable at a glance on a phone.
- **Visual**: what is shown (a word animating in, a screenshot, a shape).
- **Voiceover** (optional): one spoken line, conversational.

## A 30-second shape

1. **Hook (0 to 3s)**: a question or a claim that stops the scroll. No logo yet.
2. **Problem (3 to 10s)**: name the pain the viewer feels.
3. **Turn (10 to 20s)**: the idea or product as the way out. Show, do not list.
4. **Proof (20 to 26s)**: one concrete result or detail.
5. **Call to action (26 to 30s)**: one next step, and the logo.

## Remotion mapping

- One React component per scene, composed in order with `<Sequence>`.
- Drive timing with `useCurrentFrame()` and the composition's `fps`.
- Keep text large and high-contrast. Mobile viewers watch muted, so the
  on-screen text must carry the message without sound.
- Set the composition size to the target format: 1080x1920 vertical or
  1920x1080 landscape.
