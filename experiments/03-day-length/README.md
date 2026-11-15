# Task 03. Length of a "day"

Question: how does the stream change as working memory fills up — where, if anywhere, does it start to degrade.
Method: `soul.stream.Stream` with a living cache, Qwen3.5-9B in 4 bits, 25 thousand tokens written by itself in one appended context,
segments of 1000 tokens, the world saying one line per segment. A control stream writes the same tokens with the cache saved and restored every segment
(`Stream.save` / `Stream.restore`), so the text is identical and only the hybrid cache is re-derived.
Measured per segment: repeated 10-token shingles, invented lines that begin with "[", mean own surprise, tokens per second. Three seeds were planned.

    ./run.sh --small     # Qwen3.5-0.8B on the CPU, 3 segments, checks that the experiment works at all
    ./run.sh             # the full day — not run as planned, see below

What came out: failed, in four attempts with four different worlds (an empty clock, a clock alone, a Wikipedia page, one word). A chat model writing alone
has no day to fill — it takes the form of the last thing it saw and repeats it: "18:00" forever, or a page retold sentence by sentence, or invented "[слово: …]"
lines. The curve of memory was never reached. The same root as task 4: every turn is a document to continue.
The mechanism of the experiment is checked: the restored stream reproduces the continuous one (repeats 0.481 against 0.484 on the small model, identical logs).

The details and the numbers are in the log entry "Task 3" in `docs/06-experiments.md`; what to do about it is in `docs/10-proposals.md`.
