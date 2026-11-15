"""Loading a model and measuring surprise.

Shared by every experiment, so that numbers stay comparable. See AGENTS.md before changing anything here.
Surprise of a token = minus the natural log of the probability the weights gave it (nats).
"""
import contextlib
import sys

import torch

DEFAULT_MODEL = "google/gemma-4-12B"
SMALL_MODEL = "Qwen/Qwen3.5-0.8B"      # for checks on the CPU


def load(model_id=DEFAULT_MODEL, device=None, four_bit=None):
    """Return (model, tokenizer). On a GPU the model is loaded in 4-bit; all base weights are frozen."""
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    if device != "cuda":
        sys.modules.setdefault("fla", None)
        sys.modules.setdefault("causal_conv1d", None)
    tok = AutoTokenizer.from_pretrained(model_id)
    if tok.pad_token_id is None:
        tok.pad_token = "<|endoftext|>"
    kw = {}
    if device == "cuda":
        kw["device_map"] = {"": 0}
        kw["dtype"] = torch.bfloat16
        if four_bit is None:
            four_bit = "bnb-4bit" not in model_id          # such repositories are already quantised
        if four_bit:
            kw["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
                bnb_4bit_compute_dtype=torch.bfloat16)
    else:
        kw["dtype"] = torch.float32
    try:
        model = AutoModelForCausalLM.from_pretrained(model_id, **kw).eval()
    except ValueError:
        from transformers import AutoModelForImageTextToText
        model = AutoModelForImageTextToText.from_pretrained(model_id, **kw).eval()
    for p in model.parameters():
        p.requires_grad_(False)
    return model, tok


def device_of(model):
    return next(model.parameters()).device


def amp(model):
    if device_of(model).type == "cuda":
        return torch.autocast("cuda", dtype=torch.bfloat16)
    return contextlib.nullcontext()


def start_id(tok):
    """The token every sequence begins with (these tokenizers have no BOS of their own)."""
    return tok.bos_token_id if tok.bos_token_id is not None else tok.convert_tokens_to_ids("<|endoftext|>")


def marker_ids(tok):
    """Service tokens the mind must never write by itself: end of text and the channel markers."""
    names = ("<|endoftext|>", "<|im_start|>", "<|im_end|>",
             "<|fim_prefix|>", "<|fim_middle|>", "<|fim_suffix|>", "<|fim_pad|>",
             "<|repo_name|>", "<|file_sep|>", "<tool_response>", "</tool_response>")
    ids = [tok.convert_tokens_to_ids(t) for t in names]
    ids += list(getattr(tok, "all_special_ids", ())) + [tok.eos_token_id, tok.pad_token_id]
    return sorted({i for i in ids if isinstance(i, int) and i >= 0})


def encode(tok, text, plain=False):
    """Token ids of text, without added special tokens. plain=True: strings that look like service
    tokens ("<|im_end|>") stay ordinary text. Use it for anything that comes from outside."""
    if isinstance(text, (list, tuple)):
        return [int(i) for i in text]
    return tok(text, add_special_tokens=False, split_special_tokens=plain)["input_ids"]


def _context_ids(tok, context, plain=False):
    bos = start_id(tok)
    if isinstance(context, (list, tuple)):
        ids = [int(i) for i in context]
        return ids if (ids and ids[0] == bos) else [bos] + ids
    return [bos] + encode(tok, context, plain)


@torch.no_grad()
def surprise(model, tok, text, context="", plain=False):
    """Surprise of every token of text given context. Returns (token ids of text, list of nats).

    Context and text may be strings or token-id sequences; strings are tokenised separately and joined,
    exactly as the stream does it."""
    c = _context_ids(tok, context, plain)
    t = encode(tok, text, plain)
    if not t:
        return [], []
    x = torch.tensor([c + t], device=device_of(model))
    with amp(model):
        logits = model(input_ids=x).logits[0, len(c) - 1:-1]
    lp = torch.log_softmax(logits.float(), dim=-1)
    tgt = torch.tensor(t, device=lp.device)
    nll = -lp[torch.arange(len(t), device=lp.device), tgt]
    return t, nll.cpu().tolist()


@torch.no_grad()
def usefulness(model, tok, before, thought, after, plain=False):
    """How much less surprising 'after' became because 'thought' stood before it (docs/03, section 4.8).

    usefulness = surprise(after | before) - surprise(after | before + thought), summed over the tokens of after.
    before, thought and after may be strings or token-id slices from a Stream."""
    c_without = _context_ids(tok, before, plain)
    c_with = c_without + encode(tok, thought, plain)
    t = encode(tok, after, plain)
    _, without = surprise(model, tok, t, context=c_without)
    _, with_ = surprise(model, tok, t, context=c_with)
    n = max(len(without), 1)
    total = sum(without) - sum(with_)
    return {"total": total, "per_token": total / n, "tokens": len(without),
            "without": sum(without) / n, "with": sum(with_) / n}
