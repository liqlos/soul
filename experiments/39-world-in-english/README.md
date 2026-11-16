# Task 39. The material in English

Question: do the reading of task 31 and the small cycle of task 32 hold on English material, so that later tasks can be compared with them?

The data (`data/`, all of it in Git): `facts.json` — the 120 facts of task 31 in English (the diary line, the paraphrase, the three question–answer pairs and the two evaluation questions; the invented `gold` words and the numbers unchanged); `vars_en.json` — the translated variable phrases the facts are built from; `general.json` — 30 English sentences for the check of the reading, with the intros they were checked against in `general_sources.json`; `articles.json` — 40 en.wikipedia articles, 12 paragraphs each; `neutral.txt` — the en.wikipedia article "Bread".
`fetch_data.py` fetched the pages once with pauses (each request repeated on HTTP 429); `make_facts_en.py` takes the variable phrase out of every Russian fact, prints it (`vars`), builds `data/facts.json` from the translated phrases (`build`) and checks every fact (`check`): the gold stands in the diary, in the paraphrase and in every answer, the digits are unchanged, no Cyrillic is left outside the gold.
`words.py` — the English lists of the measures (first person, addressing, stop words).

Run: `./run.sh --small --stage memory --round smallcheck` and `./run.sh --small --stage cycle --round smallcheck` — checks on the CPU;
`./run.sh --stage general --round general` (the check of the reading, 1 min), `./run.sh --stage memory --round pilot --seeds 0` (15 min), `./run.sh --stage memory --round seeds3` (45 min),
`./run.sh --stage cycle --round pilot --seeds 0` (15 min), `./run.sh --stage cycle --round seeds3` (45 min) — on the GPU, which the script takes and gives back itself.
`python3 table_memory.py out/results_seeds3.json` and `python3 table_cycle.py out/results_seeds3.json` print the tables.

Result: see `docs/06-experiments.md`, the entry "Task 39. The material in English".
