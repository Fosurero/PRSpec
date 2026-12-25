"""Reprice recorded Meta usage offline, without looking up credentials or making requests."""

import argparse
import json
from decimal import Decimal
from pathlib import Path

# USD per million tokens, standard uncached, 2026-12-25.
# https://dev.meta.ai/products/meta-model-api
RATES = {
    "muse-spark-1.3": (Decimal("1.25"), Decimal("4.25")),
    "muse-wonder-1.0": (Decimal("4"), Decimal("20")),
}


def estimate(paths, primary_only=False):
    inputs = outputs = calls = 0
    usd = Decimal(0)
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        for result in data.get("results", [data]):
            records = [result]
            if not primary_only:
                for issue in result.get("issues", []):
                    verify = issue.get("verification")
                    if verify:
                        rounds = verify.get("calls", [])
                        if len(rounds) != verify.get("rounds"):
                            raise ValueError(f"{path}: verification usage missing. Use --primary-only for a subtotal.")
                        records.extend(rounds)
            for call in records:
                meta = call.get("meta", {})
                model = meta.get("model")
                if model not in RATES:
                    raise ValueError(f"{path}: no standard Meta rate for {model!r}")
                i, o = meta.get("prompt_token_count"), meta.get("candidates_token_count")
                if any(type(n) is not int or n < 0 for n in (i, o)):
                    raise ValueError(f"{path}: missing or invalid usage")
                inputs += i
                outputs += o
                calls += 1
                price_in, price_out = RATES[model]
                usd += (i * price_in + o * price_out) / 1_000_000
    if not calls:
        raise ValueError("No recorded calls")
    return calls, inputs, outputs, usd


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="PRSpec analyze JSON or individual scoreboard raw JSON")
    parser.add_argument("--primary-only", action="store_true", help="exclude verification requests")
    args = parser.parse_args()
    try:
        calls, inputs, outputs, usd = estimate(args.paths, args.primary_only)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    scope = "primary only" if args.primary_only else "recorded calls"
    print(f"{scope}: {calls} calls, {inputs} input, {outputs} output, estimated USD {usd:f}")
