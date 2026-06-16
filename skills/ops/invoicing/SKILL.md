---
name: invoicing
description: Turn a plain-language description of work into a clean, totaled invoice with line items, tax, and a real due date from payment terms. Use when the user needs to bill a client. Runs a deterministic script so the math is always right.
metadata:
  category: ops
  model: local-first
---

# Invoicing

## When to use this

The user needs to bill a client and wants the numbers correct without opening a
spreadsheet. The model parses the plain-language request; a script does the
math so totals and due dates are never wrong.

## Inputs

- Who is billing whom: your name or business, and the client.
- Line items: description, quantity, unit price.
- Currency and tax rate, if any.
- Payment terms: for example "net 15" means due 15 days from the issue date.

## Steps

1. Parse the request into structured line items. Confirm any ambiguous number
   with the user before billing.
2. Write the items, currency, tax rate, terms, and dates into a JSON object
   matching [scripts/example_invoice.json](scripts/example_invoice.json).
3. Run the generator. It totals the items, applies tax, and computes the due
   date from the terms:

   ```bash
   python scripts/generate_invoice.py path/to/invoice.json > INVOICE.md
   ```

4. Show the result. The model never does the arithmetic itself.

## Model

Default: local Ollama (`llama3.1:8b`) parses the plain-language request.
Cheap cloud fallback: not needed. Parsing a short billing request is trivial
for a local model. The math is deterministic regardless of model.

## Output

A finished `INVOICE.md` with line items, subtotal, tax, total, and due date.
This skill creates the invoice document. It does not send it or take payment.
