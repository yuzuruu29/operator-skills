---
name: frugal-rerouter
description: Route each task to the cheapest model that can do it well, defaulting to a local Ollama model and escalating to cheap cloud only when the task needs it. Use when the user wants to cut model spend without hand-picking a model for every job.
metadata:
  category: ai-routing
  model: local-first
---

# Frugal Rerouter

## When to use this

You run many small tasks and do not want to pay cloud prices for work a local
model handles fine. This skill applies a simple rule: try local first, escalate
only when the task genuinely needs more. It encodes the policy every other
skill in this repo follows.

## The policy

1. **Default to local.** Send the task to a local Ollama model first
   (`llama3.1:8b` for general work).
2. **Escalate on cause, not by default.** Move to a larger local model, then to
   cheap cloud, only when the task hits a real limit. The limits are in
   [references/routing-policy.md](references/routing-policy.md).
3. **Stop at "good enough".** The cheapest model that clears the quality bar
   wins. Do not reach for a bigger model out of habit.

## Steps

1. Describe the task: its complexity, whether it needs vision, and the rough
   context size in tokens.
2. Get a routing recommendation:

   ```bash
   python scripts/route.py --complexity medium --context-tokens 4000
   python scripts/route.py --complexity high --needs-vision --context-tokens 30000
   ```

3. Run the task on the recommended tier. If the output misses the bar, re-run
   one tier up and note why, so the policy improves.

## Model

This skill is the router, so it is the policy itself. The router logic is a
deterministic script, not a model call. Default execution tier: local Ollama.
Cheap cloud fallback: named per task by the script's output.

## Output

A routing decision (tier, model, reason) you can act on. This skill recommends
where to run a task. It does not run the task itself.
