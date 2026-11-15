"""Task __NN__: <the question in one line>."""
import json
import sys
import time

from soul import lm                    # load, surprise, usefulness
# from soul.stream import Stream       # stream: perceive (the world writes), think (it writes itself)
# from soul import sleep               # adapter: add_adapter, item, windows, train, scale_adapter

SEEDS = [1, 2, 3]


def main():
    small = "--small" in sys.argv
    model_id = lm.SMALL_MODEL if small else lm.DEFAULT_MODEL
    model, tok = lm.load(model_id)
    results = {"task": "__NN__", "model": model_id, "small": small, "seeds": SEEDS,
               "started": time.strftime("%Y-%m-%d %H:%M"), "rows": []}

    # ... experiment: for every seed and every condition add a row to results["rows"] ...

    with open("results.json" if not small else "out/results_small.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
