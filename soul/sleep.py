"""Sleep: moving what was lived from the working memory into the weights (docs/03, sections 4.7-4.8).

The base model stays frozen; what is lived goes into a small trainable add-on (LoRA).
Every token has its own weight in the loss, so that what the world wrote and what the mind wrote
can be learned with different strength (weight 0: context only).
"""
import math
import random

import torch
import torch.nn.functional as F

from . import lm

TARGET_SUFFIXES = ("q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj",
                   "in_proj_qkv", "in_proj_z", "in_proj_b", "in_proj_a", "out_proj")


def add_adapter(model, r=16, alpha=32, seed=0):
    """Wrap the model with a fresh add-on. A fresh add-on changes nothing until it is trained.
    The random start of the add-on is fixed by seed, so that a seed of an experiment varies the add-on too."""
    from peft import LoraConfig, get_peft_model
    names = [n for n, mod in model.named_modules()
             if isinstance(mod, torch.nn.Linear) and n.rsplit(".", 1)[-1] in TARGET_SUFFIXES
             and "visual" not in n and "vision" not in n]
    if not names:
        raise ValueError("no layers to adapt were found in this model")
    cfg = LoraConfig(r=r, lora_alpha=alpha, lora_dropout=0.0, bias="none", target_modules=names, task_type="CAUSAL_LM")
    state = torch.random.get_rng_state()
    cuda_state = torch.cuda.get_rng_state_all() if torch.cuda.is_available() else None
    torch.manual_seed(int(seed))
    try:
        model = get_peft_model(model, cfg)
    finally:
        torch.random.set_rng_state(state)
        if cuda_state is not None:
            torch.cuda.set_rng_state_all(cuda_state)
    model.eval()
    return model


def item(tok, text, weight=1.0, plain=False):
    """One training item from a piece of text: (ids, weights)."""
    ids = [lm.start_id(tok)] + lm.encode(tok, text, plain)
    return ids, [0.0] + [float(weight)] * (len(ids) - 1)


def windows(ids, weights, size=2048, stride=1536, start_token=None):
    """Cut one long stream into overlapping training items. In every window but the first, the first
    size - stride tokens are context only (weight 0), so every token is learned exactly once."""
    if not 0 < stride <= size:
        raise ValueError("need 0 < stride <= size")
    out, start = [], 0
    while True:
        i, w = list(ids[start:start + size]), [float(v) for v in weights[start:start + size]]
        if start > 0:
            for k in range(min(size - stride, len(w))):
                w[k] = 0.0
            if start_token is not None:
                i = [int(start_token)] + i
                w = [0.0] + w
        if len(i) > 1 and any(v > 0 for v in w[1:]):
            out.append((i, w))
        if start + size >= len(ids):
            return out
        start += stride


def _inner(model):
    return model.base_model.model if hasattr(model, "peft_config") else model


def _loss(model, x, m, w):
    inner = _inner(model)
    sel = w[:, 1:] > 0
    with lm.amp(model):
        if hasattr(inner, "model") and hasattr(inner, "lm_head"):      # the head only where it is needed: saves memory
            h = inner.model(input_ids=x, attention_mask=m).last_hidden_state
            logits = inner.lm_head(h[:, :-1][sel])
        else:
            logits = model(input_ids=x, attention_mask=m).logits[:, :-1][sel]
    ce = F.cross_entropy(logits.float(), x[:, 1:][sel], reduction="none")
    ww = w[:, 1:][sel]
    return (ce * ww).sum() / ww.numel()


def train(model, tok, items, epochs=3, lr=2e-4, batch_size=8, seed=0, checkpointing=True, log=print):
    """Train the add-on on items = [(ids, weights), ...]. weights[i] is the weight of predicting ids[i];
    ids[0] is never predicted. Returns the mean loss of every epoch.

    checkpointing saves memory on a GPU at the cost of speed; without it a 9B model does not fit in 14 GB."""
    params = [p for p in model.parameters() if p.requires_grad]
    if not params:
        raise ValueError("nothing to train: call add_adapter first")
    items = [(i, w) for i, w in items if len(i) > 1 and any(v > 0 for v in w[1:])]
    if not items:
        raise ValueError("no item has a token with a positive weight")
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
                loss = _loss(model, x.to(dev), m.to(dev), w.to(dev))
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


def get_state(model):
    """A copy of the add-on's weights (a snapshot of the mind)."""
    from peft import get_peft_model_state_dict
    return {k: v.detach().to("cpu", copy=True) for k, v in get_peft_model_state_dict(model).items()}


def set_state(model, state):
    from peft import set_peft_model_state_dict
    set_peft_model_state_dict(model, state)


@torch.no_grad()
def scale_adapter(model, factor):
    """Multiply everything the add-on has learned by factor (0: back to the base model; 0.9: fade by a tenth)."""
    if factor < 0:
        raise ValueError("factor must be >= 0")
    if factor == 0:
        for name, p in model.named_parameters():
            if "lora_B" in name:
                p.zero_()
        return
    s = math.sqrt(factor)
    for name, p in model.named_parameters():
        if "lora_A" in name or "lora_B" in name:
            p.mul_(s)


def save_adapter(model, path):
    model.save_pretrained(path)


def load_adapter(model, path):
    import os
    from safetensors.torch import load_file
    set_state(model, load_file(os.path.join(path, "adapter_model.safetensors")))
