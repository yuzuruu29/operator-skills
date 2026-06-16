#!/usr/bin/env python3
"""
Deterministic invoice generator.

Reads an invoice JSON file (or stdin) and prints a Markdown invoice with the
math done correctly: line totals, subtotal, tax, grand total, and a due date
computed from payment terms.

Dependencies: Python 3.8+ standard library only.

Usage:
    python generate_invoice.py invoice.json > INVOICE.md
    cat invoice.json | python generate_invoice.py > INVOICE.md

See example_invoice.json for the expected schema.
"""

import json
import sys
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal


def money(value, symbol):
    """Format a Decimal as currency with two places, half-up rounding."""
    q = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{symbol}{q:,.2f}"


def parse_issue_date(raw):
    if not raw:
        return date.today()
    return datetime.strptime(raw, "%Y-%m-%d").date()


def net_days(terms):
    """Extract N from 'net 15'. Default 0 (due on receipt) if unparseable."""
    if not terms:
        return 0
    digits = "".join(c for c in str(terms) if c.isdigit())
    return int(digits) if digits else 0


def build(invoice):
    symbol = invoice.get("currency_symbol", "$")
    issue = parse_issue_date(invoice.get("issue_date"))
    terms = invoice.get("terms", "net 0")
    due = issue + timedelta(days=net_days(terms))

    lines = []
    subtotal = Decimal("0")
    for item in invoice["line_items"]:
        qty = Decimal(str(item["quantity"]))
        unit = Decimal(str(item["unit_price"]))
        total = qty * unit
        subtotal += total
        lines.append((item["description"], qty, unit, total))

    tax_rate = Decimal(str(invoice.get("tax_rate", 0)))
    tax = (subtotal * tax_rate / Decimal("100"))
    grand = subtotal + tax

    out = []
    out.append(f"# Invoice {invoice.get('number', '')}".rstrip())
    out.append("")
    out.append(f"**From:** {invoice.get('from', '')}  ")
    out.append(f"**Bill to:** {invoice.get('to', '')}  ")
    out.append(f"**Issued:** {issue.isoformat()}  ")
    out.append(f"**Terms:** {terms}  ")
    out.append(f"**Due:** {due.isoformat()}")
    out.append("")
    out.append("| Description | Qty | Unit | Amount |")
    out.append("| --- | ---: | ---: | ---: |")
    for desc, qty, unit, total in lines:
        out.append(f"| {desc} | {qty:g} | {money(unit, symbol)} | {money(total, symbol)} |")
    out.append("")
    out.append(f"**Subtotal:** {money(subtotal, symbol)}  ")
    if tax_rate > 0:
        out.append(f"**Tax ({tax_rate:g}%):** {money(tax, symbol)}  ")
    out.append(f"**Total due:** {money(grand, symbol)}")
    notes = invoice.get("notes")
    if notes:
        out.append("")
        out.append(f"_{notes}_")
    out.append("")
    return "\n".join(out)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as fh:
            invoice = json.load(fh)
    else:
        invoice = json.load(sys.stdin)
    sys.stdout.write(build(invoice))


if __name__ == "__main__":
    main()
