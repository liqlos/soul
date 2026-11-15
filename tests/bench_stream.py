"""Speed of the stream on the GPU with the working model, and a look at what it writes.
Run inside a reservation:  bin/gpu.sh take 1 && PYTHONPATH=. HF_HOME=$PWD/.hf .venv/bin/python tests/bench_stream.py; bin/gpu.sh give"""
import os
import sys
import time

import torch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from soul import lm                 # noqa: E402
from soul.stream import Stream      # noqa: E402

WORLD = ("Baikal is a lake of tectonic origin in the south of Eastern Siberia, the deepest lake on the planet "
         "and the largest natural reservoir of fresh water. The lake and its shores are known for a unique variety "
         "of plants and animals, most of the animal species are endemic. ")


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    t = time.time()
    model, tok = lm.load(os.environ.get("SOUL_TEST_MODEL", lm.DEFAULT_MODEL))
    print("load: %.0f s on %s" % (time.time() - t, lm.device_of(model)))
    st = Stream(model, tok, seed=0)
    t = time.time()
    s = st.perceive(WORLD * 4, channel="world")
    dt = time.time() - t
    print("world writes: %d tokens in %.1f s = %.0f tokens/s; mean surprise %.2f (first copy %.2f, fourth copy %.2f)"
          % (len(s), dt, len(s) / dt, sum(s) / len(s), sum(s[:len(s) // 4]) / (len(s) // 4), sum(s[-(len(s) // 4):]) / (len(s) // 4)))
    t = time.time()
    out = st.think(n)
    dt = time.time() - t
    print("mind writes: %d tokens in %.1f s = %.1f tokens/s; mean own surprise %.2f" % (n, dt, n / dt, st.mean_surprise("self")))
    if torch.cuda.is_available():
        print("peak GPU memory: %.1f GB" % (torch.cuda.max_memory_allocated() / 2 ** 30))
    print("--- what it wrote ---")
    print(out)


if __name__ == "__main__":
    main()
