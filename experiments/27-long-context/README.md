# Task 27. Long context and chunked loss on Gemma-4-12B

Question: what is the longest stream at 4 bits that still trains in one night, and does a loss computed in chunks (instead of over the whole 262K vocabulary for every position at once)
let 8 bits or longer training pieces fit?

Run: `./run.sh --small` — the check that the chunked loss equals the shared one (CPU, 1 min); then `./run.sh --context`, `./run.sh --train`, `./run.sh --day` on the GPU.

Method: `chunked.py` is a copy of `soul.sleep._loss` and `soul.sleep.train` with the logits computed per chunk of 256 positions (the shared code is not changed); the same adapter
(rank 16, alpha 32, checkpointing) and schedule, so only the chunking differs. Grid: context at 32K/65K/131K/262K with 4 and 8 bits; training pieces of 2048/4096/8192 at 4 bits and
as far as they fit at 8 bits, each with the shared loss and the chunked one; a day-shaped cell (a 32K stream, then four pieces of 2048).

**Result.** The chunked loss is the same computation (loss and gradient norm agree with the shared one) and costs no speed. At 4 bits it raises the longest piece that trains from
4096 tokens (20.9 GiB) to at least 8192 (19.0 GiB, where the shared loss needs 8.00 GiB more than the card has); after a 32K stream, training on its last 8K tokens in four pieces of 2048 takes 11.2 GiB and
14.3 s after the stream is built (speed and memory only, no recall measured) (the stream itself takes 29 s). At 8 bits the chunked loss makes 2048-token pieces fit (21.2 GiB) and 4096 still fails by 122 MiB, so 8 bits
stays unusable for a night. The context numbers reproduce task 25: 262K tokens peak at 12.79 GiB in 4 bits and 17.74 GiB in 8.

The numbers: `out/results.json`; the log: `out/run.log`. Details, the cells that ran out of memory and the flaws: the entry "Task 27. Long context and chunked loss on Gemma-4-12B"
in `docs/06-experiments.md`.
