# operator-skills

**The skills that run a one-person business. Local-model-first, free to run.**

You are the founder, the marketer, the bookkeeper, and the support desk. Every
hour you spend rewriting the same proposal or rebuilding the same invoice is an
hour you do not spend on paid work. These are the skills that take those jobs
off your plate. They run on a local model by default, so the marginal cost of
running them is your electricity bill, not an API meter.

> **Demo:** a 60-second walkthrough is coming. The shot list lives in
> [docs/DEMO.md](docs/DEMO.md). Once recorded, the GIF drops in here.

## Install

These are agent skills (`SKILL.md` + optional scripts). Drop them where your
agent looks for skills.

```bash
git clone https://github.com/yuzuruu29/operator-skills
# Claude Code: copy the ones you want into your skills directory
cp -r operator-skills/skills/ops/invoicing ~/.claude/skills/
```

Or install a whole category:

```bash
cp -r operator-skills/skills/marketing/* ~/.claude/skills/
```

Then ask your agent in plain language. Taglish works too:

```
"Gawin mong invoice si client na to, 8 hours at PHP 1,500 per hour,
net 15 terms." → ops/invoicing fills the template, totals it, sets the due date.
```

## 5 skills to start

If you try nothing else, try these. They pay for themselves in the first week.

| Skill | What it does for you |
| --- | --- |
| [ops/invoicing](skills/ops/invoicing/SKILL.md) | Turns a line of plain text into a clean, totaled invoice with a real due date. |
| [ops/client-onboarding](skills/ops/client-onboarding/SKILL.md) | Spins up a new client kit: welcome note, intake questions, kickoff agenda. |
| [marketing/copywriting](skills/marketing/copywriting/SKILL.md) | Writes landing and email copy that leads with the buyer's pain, not yours. |
| [writing/humanizer](skills/writing/humanizer/SKILL.md) | Strips the AI tells out of any draft so it reads like you wrote it. |
| [ai-routing/frugal-rerouter](skills/ai-routing/frugal-rerouter/SKILL.md) | Sends each task to the cheapest model that can do it. Local first. |

## Full index

### marketing
| Skill | Job |
| --- | --- |
| [copywriting](skills/marketing/copywriting/SKILL.md) | Conversion copy for pages and emails, pain-first. |
| [seo-audit](skills/marketing/seo-audit/SKILL.md) | On-page SEO audit with a prioritized fix list. |
| [cro-teardown](skills/marketing/cro-teardown/SKILL.md) | Conversion rate teardown of a page, friction ranked by impact. |
| [ad-angles](skills/marketing/ad-angles/SKILL.md) | Distinct ad angles from one offer, mapped to awareness stage. |

### content
| Skill | Job |
| --- | --- |
| [repurpose](skills/content/repurpose/SKILL.md) | One source asset into platform-native posts, no copy-paste. |
| [geo-optimizer](skills/content/geo-optimizer/SKILL.md) | Generative Engine Optimization: shape content to be cited by AI answers. |

### ops
| Skill | Job |
| --- | --- |
| [client-onboarding](skills/ops/client-onboarding/SKILL.md) | New-client kit: welcome, intake, kickoff. |
| [invoicing](skills/ops/invoicing/SKILL.md) | Plain text to a totaled invoice with due dates. |
| [financial-tracker](skills/ops/financial-tracker/SKILL.md) | Monthly profit and loss from a transactions CSV. |

### research
| Skill | Job |
| --- | --- |
| [paper-writer](skills/research/paper-writer/SKILL.md) | Structure and draft a technical paper or whitepaper from notes. |

### writing
| Skill | Job |
| --- | --- |
| [stop-slop](skills/writing/stop-slop/SKILL.md) | Remove predictable AI patterns from prose before you ship it. |
| [humanizer](skills/writing/humanizer/SKILL.md) | Rewrite a draft to sound like a person, not a model. |

### ai-routing
| Skill | Job |
| --- | --- |
| [frugal-rerouter](skills/ai-routing/frugal-rerouter/SKILL.md) | Route each task to the cheapest capable model, local first. |

### product
| Skill | Job |
| --- | --- |
| [ui-ux-review](skills/product/ui-ux-review/SKILL.md) | Heuristic review of a screen with concrete, ranked fixes. |

### media
| Skill | Job |
| --- | --- |
| [remotion-video](skills/media/remotion-video/SKILL.md) | Script and scaffold a short Remotion video from a content brief. |

## Why local-first

Every skill that calls a model defaults to a local one through
[Ollama](https://ollama.com), so a busy week does not turn into a surprise API
bill. Each skill names a cheap cloud fallback for the rare job that needs more
horsepower. You decide when to spend. The [ai-routing/frugal-rerouter](skills/ai-routing/frugal-rerouter/SKILL.md)
skill automates that decision.

## Quality

Every skill passes the validator in
[scripts/validate_skills.py](scripts/validate_skills.py) on every push. Valid
frontmatter, lean bodies, no hardcoded paths, security-reviewed scripts. If it
is in `skills/`, it shipped clean. See [CONTRIBUTING.md](CONTRIBUTING.md) for
the bar.

## License

MIT. See [LICENSE](LICENSE).
