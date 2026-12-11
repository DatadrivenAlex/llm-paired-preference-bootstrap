'Estimate uncertainty in an LLM preference test using paired item-level judgments.'

import random
from statistics import fmean


def analyze(data):
    items = data["items"]
    votes = {"a": 1, "b": -1, "tie": 0}
    if len(items) < 2 or any(not labels for labels in items.values()):
        raise ValueError("supply at least two rated items")
    scores = [fmean(votes[label] for label in items[key]) for key in sorted(items)]
    draws = data.get("draws", 2000)
    if type(draws) is not int or not 100 <= draws <= 20000:
        raise ValueError("draws must be an integer between 100 and 20000")
    rng = random.Random(data.get("seed", 0))
    samples = sorted(fmean(rng.choices(scores, k=len(scores))) for _ in range(draws))
    return {"items": len(scores), "preference_delta": fmean(scores),
            "interval_95": [samples[int((draws - 1) * q)] for q in (0.025, 0.975)]}


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
