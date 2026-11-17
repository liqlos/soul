# Task 33. Tail tokens and the temperature

Question: does the stream of task 3 break after a token from the far tail of the distribution, and does a
lower temperature move the point of degradation? (Plan, task 33.)

First half, no GPU (`tail.py`): on the observer logs of task 3 (three seeds of 30,000 own tokens), a tail token
is an own token with surprise above 6 nats; the mean surprise and the share of already-seen 10-token shingles in
the 50 own tokens after it against the 50 after an ordinary token, and the same before it; the number of tail
tokens in the 500 before the point of degradation against every other 500-token window.

Second half, GPU (`temperature.py`): the English world of task 39 (40 en.wikipedia articles, 5 per seed), a
paragraph then 150 own tokens, 2000 own tokens, temperatures 0.7, 0.9 and 1.0, three seeds; per 500 own tokens
`recur`, the topic, the share of tail tokens and the mean own surprise; the point where `recur` first stays
above 0.1.

    ./run.sh --small --round smallcheck     CPU, small model
    ./run.sh --round pilot --seeds 0        GPU, one seed
    ./run.sh --round seeds3                 GPU, three seeds
    .venv/bin/python tail.py                no GPU, the first half

Results: `docs/06-experiments.md`, "Task 33. Tail tokens and the temperature"; `out/tail_first_half.json`,
`out/results_<round>.json`.
