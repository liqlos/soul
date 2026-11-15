# Task 05. Input by surprise

Question: does the deviation from what is usual for a channel beat raw surprise at deciding what gets into the stream (section 4.5).
Method: `soul.stream.Stream`; `peek_surprise` scores a candidate before it is written, `perceive` writes it if the gate admits it. The world says one message
every 6 of the mind's own tokens; at message 60 of 120 it switches (a quiet symbol for another, one noise vocabulary for another, noise for a meaningful mail).
Channels: quiet, noisy, noisy with a meaningful message, always new, varied noise. Gates: `always` (the control — everything enters), `raw` (surprise above 3 nats),
`habit` (4.5's formula over admitted messages), `habit_all` (the same over every message the channel said). Three seeds.

    ./run.sh --small     # Qwen3.5-0.8B on the CPU, 20 messages
    ./run.sh             # Qwen3.5-9B in 4 bits, 5 channels x 3 seeds x 4 gates, about 45 min

What came out: the `always` gate is 100% everywhere, so the pipe works. As written, 4.5's gate goes deaf to a quiet channel's own change (never admitted, 3 seeds of 3),
while in a noisy channel a meaningful message does get in at once (3 seeds of 3) — and raw surprise is not worse anywhere. Taking the channel's usual over
everything the channel said (`habit_all`) fixes the quiet channel (the change is admitted on 3 seeds, still under 10%) but lets ordinary noise in with it in the noisy channel.
A proposal is in `docs/10-proposals.md`; the numbers and the flaws are in the log entry "Task 5" in `docs/06-experiments.md`.
