# Task 31. Memory read by surprise

Question: can a day that is in the adapter be read without asking anything, and with this reading which night remembers
without false memories — the raw diary or the question–answer cards?

The reading: take a fact's `paraphrase` (a wording the night never saw, it contains the `gold` word) and make ten sentences
from it, the true one and nine with the gold replaced by the gold of nine other facts of the same `answer_kind`. Score each
by its total surprise (`soul.lm.surprise`, plain text, no context). Recalled if the true sentence is the cheapest; the margin
is the best wrong total minus the true one. `same day` (wrong words of the same lived day: binding) and `other days` (wrong
words of days never lived: familiarity) are reported apart; a word of the lived day winning on an unlived fact is a false memory.

    ./run.sh --small --round smallcheck      # CPU, 3 min: the mechanics with the small model
    ./run.sh --stage general --round general # GPU, 1 min: the check of the reading itself, 30 general sentences, no night
    ./run.sh --stage main --seeds 0 --round pilot   # GPU, 12 min
    ./run.sh --stage main --round seeds3            # GPU, 40 min, three seeds of three conditions
    python3 table.py out/results_seeds3.json        # the tables

What came out (three seeds; the reading check 29 of 30 with no night): the lived recall is 0.167 / 0.367 / 0.467 for `stream`
and 0.600 / 0.467 / 0.467 for `cards` against a floor of 0.233 / 0.200 / 0.200 (the plan's chance of 0.10 is not the floor).
The night mostly gives familiarity: a trained word beats untrained ones in 0.78 and 0.99 of the lived facts, and a word of
the lived day wins in 0.73 and 0.84 of the facts of days never lived (0.27 with no night). The full entry is in
`docs/06-experiments.md`, "Task 31. Memory read by surprise".
