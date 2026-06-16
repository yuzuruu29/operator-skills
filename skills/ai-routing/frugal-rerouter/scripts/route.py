#!/usr/bin/env python3
"""
Frugal model router.

Given a task's shape, recommend the cheapest tier that can do it well. The bias
is local-first: a task escalates to cloud only when it exceeds local limits or
needs a capability the local tier lacks.

Dependencies: Python 3.8+ standard library only.

The model names below are defaults you can edit for your own setup. The routing
logic is what matters: try local, escalate on cause.

Usage:
    python route.py --complexity medium --context-tokens 4000
    python route.py --complexity high --needs-vision --context-tokens 30000
"""

import argparse

# Approximate context ceiling (in tokens) for the small local model. Tasks
# above this escalate because they will not fit or will degrade.
LOCAL_SMALL_CONTEXT_LIMIT = 8000
# Above this, even a large local model is risky on a typical solo machine.
LOCAL_LARGE_CONTEXT_LIMIT = 32000

TIERS = {
    "local-small": ("Ollama llama3.1:8b", "local, free to run"),
    "local-large": ("Ollama llama3.1:70b", "local if your machine has the RAM, still free"),
    "cloud-cheap": ("a small hosted model (cheap cloud fallback)", "metered, pennies per call"),
    "cloud-vision": ("a small hosted multimodal model", "metered, needed for images"),
}


def route(complexity, needs_vision, context_tokens):
    reasons = []

    if needs_vision:
        reasons.append("task needs vision; the default local text model cannot see images")
        return "cloud-vision", reasons

    if context_tokens > LOCAL_LARGE_CONTEXT_LIMIT:
        reasons.append(f"context {context_tokens} tokens exceeds the local ceiling "
                       f"({LOCAL_LARGE_CONTEXT_LIMIT}); escalate to cloud")
        return "cloud-cheap", reasons

    if complexity == "high":
        reasons.append("high reasoning complexity benefits from a larger model")
        if context_tokens > LOCAL_SMALL_CONTEXT_LIMIT:
            reasons.append(f"context {context_tokens} tokens is above the small-model "
                           f"limit ({LOCAL_SMALL_CONTEXT_LIMIT})")
        return "local-large", reasons

    if context_tokens > LOCAL_SMALL_CONTEXT_LIMIT:
        reasons.append(f"context {context_tokens} tokens is above the small-model "
                       f"limit ({LOCAL_SMALL_CONTEXT_LIMIT}); use the larger local model")
        return "local-large", reasons

    reasons.append("low-to-medium complexity and small context fit the local small model")
    return "local-small", reasons


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--complexity", choices=["low", "medium", "high"], default="medium")
    ap.add_argument("--needs-vision", action="store_true")
    ap.add_argument("--context-tokens", type=int, default=2000)
    args = ap.parse_args()

    tier, reasons = route(args.complexity, args.needs_vision, args.context_tokens)
    model, note = TIERS[tier]

    print(f"Tier:   {tier}")
    print(f"Model:  {model} ({note})")
    print("Why:")
    for r in reasons:
        print(f"  - {r}")
    if tier.startswith("local"):
        print("Escalate only if the output misses your quality bar.")


if __name__ == "__main__":
    main()
