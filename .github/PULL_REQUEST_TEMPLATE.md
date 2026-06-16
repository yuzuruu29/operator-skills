## What this adds or changes

One or two sentences.

## Skill checklist

If this PR adds or edits a skill, confirm:

- [ ] `SKILL.md` has valid frontmatter: `name` (kebab-case) and `description`
- [ ] Body is lean. Detail lives in `references/`, not the main file
- [ ] Scripts exist only for deterministic, reliability-critical steps
- [ ] No hardcoded absolute paths anywhere
- [ ] Bundled scripts were security-reviewed (no secrets, no blind `curl | sh`)
- [ ] If it calls a model, it defaults to local Ollama and names a cheap cloud fallback
- [ ] Acronyms are defined on first use
- [ ] `python scripts/validate_skills.py skills` passes locally

## Copy checklist

- [ ] Active voice, no em dashes, no AI tells
- [ ] Honest. No vanity metrics, no inflated claims
