# Routing policy

The rule is simple: try local, escalate on cause. These are the causes.

## Escalation triggers

A task moves up a tier only when one of these is true:

- **Vision.** The task needs to read an image. The default local text model
  cannot, so route to a multimodal model.
- **Context size.** The input is too large for the tier's window. A small local
  model handles short tasks; long documents need a larger local model or cloud.
- **Reasoning depth.** Multi-step reasoning, careful synthesis, or a final
  coherence pass on a long document benefits from a stronger model.
- **Quality miss.** The local output was tried and fell short of the bar. Re-run
  one tier up and note why.

## Tiers, cheapest first

1. **local-small** (`llama3.1:8b`): general copy, parsing, short edits, summaries.
   Free to run. This is the default for most operator tasks.
2. **local-large** (`llama3.1:70b`): longer documents, tighter reasoning, if your
   machine has the memory. Still free.
3. **cloud-cheap** (a small hosted model): when local cannot fit the context or
   the quality bar is high. Metered, but pennies per call.
4. **cloud-vision** (a small hosted multimodal model): only when the task needs
   to see an image.

## The point

The cheapest model that clears the bar wins. Reaching for a bigger model by
habit is how a one-person business ends up with a surprising API bill. Start
local, escalate only when the task forces it.
