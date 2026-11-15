import gc
import json
import os
import re
import sys
import time

import torch

from soul import sleep
from soul.stream import Stream
import run as R

HERE = os.path.dirname(os.path.abspath(__file__))


def drop_cache(model_id):
    from huggingface_hub import scan_cache_dir
    info = scan_cache_dir()
    revs = [r.commit_hash for repo in info.repos if repo.repo_id == model_id for r in repo.revisions]
    if revs:
        info.delete_revisions(*revs).execute()


def recon(key, bits):
    spec = R.MODELS[key]
    mid = spec["id"]
    rec = dict(key=key, model=mid, bits=bits)
    t0 = time.time()
    try:
        from huggingface_hub import snapshot_download
        snapshot_download(mid)
        rec["download_s"] = round(time.time() - t0, 1)
        t0 = time.time()
        torch.cuda.reset_peak_memory_stats()
        model, tok = R.load_model(mid, bits)
        rec["load_s"] = round(time.time() - t0, 1)
        rec["weights_gib"] = round(torch.cuda.memory_allocated() / 2**30, 2)
        rec["load_peak_gib"] = round(torch.cuda.max_memory_allocated() / 2**30, 2)
        rec["model_class"] = type(model).__name__
        kinds = {}
        for n, p in model.named_parameters():
            kinds[str(p.dtype)] = kinds.get(str(p.dtype), 0) + p.numel()
        rec["param_dtypes_B"] = {k: round(v / 1e9, 2) for k, v in kinds.items()}
        world = json.load(open(os.path.join(HERE, "data", "world.json"), encoding="utf-8"))
        title = list(world)[0]
        st = Stream(model, tok, seed=0, framing=None)
        for p in world[title]:
            st.perceive(p, channel="world")
        t0 = time.time()
        txt = st.think(200)
        dt = time.time() - t0
        rec["tok_s"] = round(200 / dt, 1)
        rec["sample"] = txt[:600]
        words = R.words(txt)
        rec["echo"] = R.echo_of(txt, " ".join(world[title]))
        del st
        gc.collect()
        torch.cuda.empty_cache()
        names = [n for n, m in model.named_modules() if isinstance(m, torch.nn.Linear) and n.rsplit(".", 1)[-1] in sleep.TARGET_SUFFIXES
                 and "visual" not in n and "vision" not in n]
        rec["lora_targets"] = len(names)
        rec["lora_example"] = names[:2]
        rec["probe"] = R.probe_fit(model, tok, [" ".join(ps) for ps in world.values()] * 3, False, world)
        rec["ok"] = True
    except Exception as e:
        rec["ok"] = False
        rec["error"] = (type(e).__name__ + ": " + str(e))[:600]
    finally:
        try:
            del model
        except Exception:
            pass
        gc.collect()
        torch.cuda.empty_cache()
        if "--keep" not in sys.argv:
            drop_cache(mid)
    json.dump(rec, open(os.path.join(HERE, "out", "recon_%s.json" % key), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(rec, ensure_ascii=False)[:1500], flush=True)


if __name__ == "__main__":
    for key in sys.argv[1].split(","):
        recon(key, 4)
