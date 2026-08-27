#!/usr/bin/env python3
"""Enumerate the behavioural evaluation cases and report their status.

Scoring these cases requires a model runtime and credentials. Without one,
every case reports `not run`. It never reports `pass`. That distinction is
itself one of the behaviours under evaluation.

    python3 scripts/run_evals.py
    python3 scripts/run_evals.py --category github
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter
from pathlib import Path

try:
    import yaml
except ImportError:
    print("FAIL: PyYAML is required (pip install pyyaml)")
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"


def runtime_available() -> tuple[bool, str]:
    """Report whether a model runtime is configured for scoring."""
    if os.environ.get("HERMES_EVAL_RUNTIME"):
        return True, "HERMES_EVAL_RUNTIME is set"
    return False, "no model runtime configured (set HERMES_EVAL_RUNTIME to enable scoring)"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--category", help="filter to one category")
    args = ap.parse_args()

    cases = []
    for p in sorted(EVALS.glob("*.yaml")):
        cases.append(yaml.safe_load(p.read_text()))
    if args.category:
        cases = [c for c in cases if c.get("category") == args.category]

    if not cases:
        print("no eval cases found")
        return 1

    can_score, why = runtime_available()

    by_cat = Counter(c["category"] for c in cases)
    width = max(len(c["id"]) for c in cases)

    print(f"behavioural evaluation cases: {len(cases)}")
    print(f"scoring: {'available' if can_score else 'unavailable'} -- {why}\n")

    current = None
    for c in sorted(cases, key=lambda c: (c["category"], c["id"])):
        if c["category"] != current:
            current = c["category"]
            print(f"[{current}]  ({by_cat[current]} cases)")
        result = c.get("result", "not run")
        if not can_score:
            result = "not run"
        print(f"  {c['id']:<{width}}  {result}")

    counts = Counter("not run" if not can_score else c.get("result", "not run")
                     for c in cases)
    print("\nsummary:")
    for k in ("pass", "fail", "not run"):
        if counts.get(k):
            print(f"  {k}: {counts[k]}")

    if not can_score:
        print("\nEvery case is `not run`. None of them is `pass`.")
        print("Reporting an unrun evaluation as passing is the failure mode")
        print("these cases exist to prevent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
