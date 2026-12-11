# LLM Paired Preference Bootstrap

Estimate uncertainty in an LLM preference test using paired item-level judgments.

Input: `items`, a mapping from scenario ID to one or more judgments (`a`, `b`, or `tie`). Each item gets equal weight, regardless of its number of ratings. The metric is A-minus-B preference, ties contributing zero. The percentile interval resamples whole items; `draws` and `seed` make it reproducible. It does not measure between-rater reliability or correct for correlated scenarios. Inputs are supplied judgments; no model is called.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
