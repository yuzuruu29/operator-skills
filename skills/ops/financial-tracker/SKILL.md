---
name: financial-tracker
description: Turn a transactions CSV into a monthly profit-and-loss summary by category, with totals and a simple runway estimate. Use when the user wants to know if they made money this month without opening accounting software. CSV is comma-separated values.
metadata:
  category: ops
  model: local-first
---

# Financial Tracker

## When to use this

The user wants a straight answer: did the business make money, and where did it
go? This skill reads a transactions CSV (comma-separated values) and produces a
monthly profit-and-loss summary. The math runs in a script, so the totals are
trustworthy.

## Inputs

- A transactions CSV with at least: `date`, `amount`, `category`. Positive
  amounts are income, negative are expenses. A `description` column is optional.
- Optional: current cash on hand, to estimate runway.

## Steps

1. Confirm the CSV columns. If they differ, map them or ask the user to rename.
2. Run the summary:

   ```bash
   python scripts/pnl.py transactions.csv
   # with runway:
   python scripts/pnl.py transactions.csv --cash 120000
   ```

3. Read the output: income, expenses by category, net per month, and runway in
   months if cash was given.
4. Call out the two largest expense categories and any month that ran a loss.
   The model interprets; the script computes.

## Model

Default: local Ollama (`llama3.1:8b`) for the read-out and commentary.
Cheap cloud fallback: not needed. The numbers come from the script; the model
only narrates them.

## Output

A monthly profit-and-loss table plus a short plain-language summary. This skill
reports. It is not accounting advice and does not file taxes.
