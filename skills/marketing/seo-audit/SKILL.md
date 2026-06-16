---
name: seo-audit
description: Run an on-page SEO audit of a single URL or HTML file and return a prioritized fix list. Use when the user wants to know why a page is not ranking and what to change first. SEO is search engine optimization.
metadata:
  category: marketing
  model: local-first
---

# SEO Audit

## When to use this

The user has a page that should rank and does not. This skill checks the
on-page signals and returns fixes ranked by effort versus impact. It does not
do backlink analysis or keyword research.

## Inputs

- The page: a URL the agent can fetch, or saved HTML.
- The target query the page should rank for.

## Steps

1. Pull the page text and head. If given a URL, fetch it; if given HTML, read it.
2. Check the on-page signals in [references/onpage-checklist.md](references/onpage-checklist.md).
3. Score each finding by impact (high, medium, low) and effort (small, large).
4. Return a table sorted high-impact-small-effort first. Each row names the
   problem, the fix, and the exact location.

## Model

Default: local Ollama (`llama3.1:8b`) for the analysis and write-up.
Cheap cloud fallback: a hosted small model only if the page is very long and
exceeds your local context window.

## Output

A ranked fix list, most valuable first. This skill flags issues and prescribes
fixes. It does not edit the live site.
