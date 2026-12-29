#!/usr/bin/env python3
"""Compute TAM, SAM and SOM from labelled low/base/high inputs.

Why a script: the model chooses the inputs, code does the arithmetic, so the
figures can be reproduced. Low and high move all inputs together, so they are
extreme bounds, not probabilities.
"""
import argparse
import json
import math
import sys

# Domain: a Factor is a labelled range; a Stage is a list of factors.
LABELS = ("[FACT", "[ESTIMATE", "[ASSUMPTION")
CASES = ("low", "base", "high")


def check(factor, is_share):
    name = factor.get("name", "?")
    try:
        low, base, high = (float(factor[c]) for c in CASES)
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"{name}: low, base and high must be numbers")
    if not 0 <= low <= base <= high:
        raise ValueError(f"{name}: need 0 <= low <= base <= high")
    # Shares above 1 would let SAM exceed TAM.
    if is_share and high > 1:
        raise ValueError(f"{name}: shares must be between 0 and 1")
    if not str(factor.get("label", "")).startswith(LABELS):
        raise ValueError(f"{name}: label must be FACT, ESTIMATE or ASSUMPTION")


def compute(data):
    for stage in ("tam", "sam", "som"):
        if not data.get(stage):
            raise ValueError(f"'{stage}' needs at least one factor")
        for factor in data[stage]:
            check(factor, is_share=stage != "tam")

    sizes, running = {}, {c: 1.0 for c in CASES}
    for stage in ("tam", "sam", "som"):
        for c in CASES:
            running[c] *= math.prod(float(f[c]) for f in data[stage])
        sizes[stage] = {c: round(running[c], 2) for c in CASES}

    factors = data["tam"] + data["sam"] + data["som"]
    base_som = sizes["som"]["base"]
    # One factor at a time, to show which input deserves a test first.
    swings = sorted(
        ({"name": f["name"],
          "som_swing": round(base_som * (f["high"] - f["low"]) / f["base"], 2)}
         for f in factors if f["base"]),
        key=lambda s: s["som_swing"], reverse=True)

    result = {"unit": data.get("unit", "unknown"), **sizes,
              "sensitivity": swings[:3],
              "assumption_inputs": f"{sum(f['label'].startswith('[ASSUMPTION') for f in factors)}/{len(factors)}"}

    top = data.get("top_down_sam", {}).get("value")
    if top and sizes["sam"]["base"]:
        gap = max(top, sizes["sam"]["base"]) / min(top, sizes["sam"]["base"])
        result["top_down_gap"] = {"ratio": round(gap, 2), "investigate": gap > 3}

    threshold = data.get("threshold")
    if threshold is not None:
        # A range that straddles the threshold is not an answer.
        som = sizes["som"]
        result["verdict"] = ("big enough" if som["low"] >= threshold
                             else "too small" if som["high"] < threshold
                             else "cannot tell")
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input_file", help="JSON file with tam, sam, som factors")
    args = ap.parse_args()
    try:
        with open(args.input_file, encoding="utf-8") as fh:
            print(json.dumps(compute(json.load(fh)), indent=2))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()