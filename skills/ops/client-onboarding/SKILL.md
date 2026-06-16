---
name: client-onboarding
description: Spin up a complete new-client kit from a short brief: a welcome note, an intake questionnaire, and a kickoff-call agenda. Use when the user lands a client and wants to start clean and look organized from day one.
metadata:
  category: ops
  model: local-first
---

# Client Onboarding

## When to use this

A new client just said yes. Before the relationship picks up momentum, this
skill generates the kit that makes you look organized and surfaces every
unknown before it becomes a problem.

## Inputs

- Client name and the service you sold them.
- Scope in one or two lines.
- Your communication norms: channel, response time, working hours.

## Steps

1. Draft the welcome note: confirm scope, set expectations, name the next step.
   Warm, short, specific.
2. Build the intake questionnaire from [references/intake-questions.md](references/intake-questions.md),
   keeping only the questions that fit the service sold.
3. Build the kickoff agenda: goals, scope confirmation, access and assets
   needed, timeline, decision-makers, and the definition of done.
4. Output all three as separate files the user can send as-is.

## Model

Default: local Ollama (`llama3.1:8b`). Onboarding text is templated and light.
Cheap cloud fallback: a hosted small model only if you want a more bespoke
voice for a high-value client.

## Output

Three files: `welcome.md`, `intake.md`, `kickoff-agenda.md`. This skill writes
the kit. It does not send emails or schedule the call.
