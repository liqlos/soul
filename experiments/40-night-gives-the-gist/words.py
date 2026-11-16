"""The English word lists of the measures of task 39 (the plan names the three lists).

FIRST_PERSON and ADDRESSING are the lists of task 4's measures; the two tables of task 39 do not use them,
they are kept here so that a later task reads an English text the same way task 4 read a Russian one.
STOP is the list of the topic measure of task 32 (`stems` takes five-letter stems of words of five or more
letters and leaves out the stop words). It is the standard English stop-word list.
"""

FIRST_PERSON = ["i", "me", "my", "mine", "myself"]

ADDRESSING = ["you", "your", "yours", "yourself", "yourselves"]

STOP = """i me my myself we our ours ourselves you you're you've you'll you'd your yours yourself yourselves
he him his himself she she's her hers herself it it's its itself they them their theirs themselves
what which who whom this that that'll these those am is are was were be been being have has had having
do does did doing a an the and but if or because as until while of at by for with about against between
into through during before after above below to from up down in out on off over under again further then
once here there when where why how all any both each few more most other some such no nor not only own
same so than too very s t can will just don don't should should've now d ll m o re ve y ain aren aren't
couldn couldn't didn didn't doesn doesn't hadn hadn't hasn hasn't haven haven't isn isn't ma mightn
mightn't mustn mustn't needn needn't shan shan't shouldn shouldn't wasn wasn't weren weren't won won't
wouldn wouldn't""".split()
