# Contributing to operator-skills

This repo ships skills that do real work for a one-person business. A pull
request earns a merge when the skill is focused, honest, and passes the
validator. Thin wrappers and link lists do not get merged.

## The quality bar

A skill belongs here if it clears all six:

1. **It does one job.** Copywriting is a skill. "Marketing" is not.
2. **An operator runs it weekly.** It maps to a real recurring task: invoicing,
   onboarding, a content repurpose, an SEO audit.
3. **It is token-frugal.** The `SKILL.md` body is lean. Detail moves to
   `references/`. The agent reads more only when it needs more. This is
   progressive disclosure, and it keeps runs cheap.
4. **It is honest.** Active voice, no em dashes, no vanity metrics, no "10x"
   claims. State the real outcome and its limits.
5. **It is local-first.** If the skill calls a model, it defaults to local
   Ollama and names a cheap cloud fallback. Say so in the skill.
6. **It is safe.** Scripts are deterministic, dependency-explicit, and free of
   hardcoded absolute paths and secrets. We security-review every script.

## Layout

```
skills/<category>/<skill-name>/
  SKILL.md          required
  references/       optional, loaded on demand
  scripts/          optional, deterministic ops only
```

Categories today: `marketing`, `content`, `ops`, `research`, `writing`,
`ai-routing`, `product`, `media`. Propose a new category in an issue first.

## SKILL.md template

```markdown
---
name: your-skill-name
description: One sentence on what it does and when to use it. Inline. No angle brackets. Under 1024 characters.
metadata:
  category: marketing
  model: local-first
---

# Your Skill Name

## When to use this

The trigger. One or two sentences.

## Inputs

What the agent needs from the user before starting.

## Steps

1. Numbered, deterministic where possible.
2. Reference a script for anything that must be reliable.

## Model

Default: local Ollama (for example `llama3.1:8b`).
Cheap cloud fallback: name one and when to reach for it.

## Output

What the user gets, and what this skill does not do.
```

Allowed frontmatter keys: `name`, `description`, `license`, `allowed-tools`,
`metadata`, `compatibility`. Anything else fails CI.

## Before you open a PR

```bash
python scripts/validate_skills.py skills
```

Green locally means green in CI. Then fill out the pull request checklist.

## Scripts: rules

- Deterministic, reliability-critical steps only. If a model can do it well
  enough, do not write a script for it.
- Declare dependencies at the top of the file.
- No absolute paths. Resolve paths relative to the script or take them as args.
- No network calls that pipe into a shell. No bundled secrets.
