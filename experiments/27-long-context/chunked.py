import math
import os
import random

import torch
import torch.nn.functional as F

from soul import lm
from soul.sleep import _inner

CHUNK = 256


def chunked_loss(model, x, m, w, chunk=CHUNK):
    inner = _inner(model)
    sel = w[:, 1:] > 0
    tgt = x[:, 1:][sel]
    ww = w[:, 1:][sel]
    total = torch.zeros((), device=x.device)
    count = 0
    with lm.amp(model):
        if hasattr(inner, "model") and hasattr(inner, "lm_head"):
            h = inner.model(input_ids=x, attention_mask=m).last_hidden_state[:, :-1]
            for i in range(0, tgt.numel(), chunk):
                logits = inner.lm_head(h[sel][i:i + chunk])
                total = total + (F.cross_entropy(logits.float(), tgt[i:i + chunk], reduction="none") * ww[i:i + chunk]).sum()
                count += logits.shape[0]
        else:
            logits_all = model(input_ids=x, attention_mask=m).logits[:, :-1]
            for i in range(0, tgt.numel(), chunk):
                lg = logits_all[sel][i:i + chunk]
                total = total + (F.cross_entropy(lg.float(), tgt[i:i + chunk], reduction="none") * ww[i:i + chunk]).sum()
                count += lg.shape[0]
    return total / max(count, 1)


def train_chunked(model, tok, items, epochs=1, lr=2e-4, batch_size=1, seed=0, checkpointing=True, log=print, chunk=CHUNK):
    params = [p for p in model.parameters() if p.requires_grad]
    if not params:
        raise ValueError("nothing to train: call add_adapter first")
    items = [(i, w) for i, w in items if len(i) > 1 and any(v > 0 for v in w[1:])]
    dev, inner = lm.device_of(model), _inner(model)
    use_ckpt = checkpointing and dev.type == "cuda" and hasattr(inner, "gradient_checkpointing_enable")
    if use_ckpt:
        inner.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=0.0)
    total = math.ceil(len(items) / batch_size) * epochs
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 0.5 * (1.0 + math.cos(math.pi * min(s, total) / total)))
    rng, history = random.Random(seed), []
    pad = tok.pad_token_id
    model.train()
    try:
        for ep in range(1, epochs + 1):
            order = list(range(len(items)))
            rng.shuffle(order)
            losses = []
            for s in range(0, len(order), batch_size):
                batch = [items[k] for k in order[s:s + batch_size]]
                T = max(len(i) for i, _ in batch)
                x = torch.full((len(batch), T), pad, dtype=torch.long)
                m = torch.zeros((len(batch), T), dtype=torch.long)
                w = torch.zeros((len(batch), T), dtype=torch.float32)
                for b, (i, ww) in enumerate(batch):
                    x[b, :len(i)] = torch.tensor(i)
                    m[b, :len(i)] = 1
                    w[b, :len(ww)] = torch.tensor(ww)
                loss = chunked_loss(model, x.to(dev), m.to(dev), w.to(dev), chunk=chunk)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(params, 1.0)
                opt.step()
                sched.step()
                opt.zero_grad(set_to_none=True)
                losses.append(float(loss.detach()))
            history.append(sum(losses) / len(losses))
            log("epoch %d/%d: loss %.4f" % (ep, epochs, history[-1]))
    finally:
        model.eval()
        if use_ckpt:
            inner.gradient_checkpointing_disable()
    return history


def equivalence(model, tok, ids, chunk=37):
    from soul import sleep
    w = [0.0] + [1.0] * (len(ids) - 1)
    x = torch.tensor([ids], device=lm.device_of(model))
    m = torch.ones((1, len(ids)), dtype=torch.long, device=lm.device_of(model))
    wt = torch.tensor([w], dtype=torch.float32, device=lm.device_of(model))
    got = {}
    for name in ("shared", "chunked"):
        grads = {}
        for _, p in model.named_parameters():
            if p.requires_grad:
                p.grad = None
        loss = sleep._loss(model, x, m, wt) if name == "shared" else chunked_loss(model, x, m, wt, chunk=chunk)
        loss.backward()
        for n, p in model.named_parameters():
            if p.requires_grad and p.grad is not None:
                grads[n] = p.grad.detach().float().norm().item()
        got[name] = dict(loss=float(loss.detach()), grad_norm=round(sum(v * v for v in grads.values()) ** 0.5, 6), n_params=len(grads))
    return got
