"""Task 39: build the English copy of the facts of task 31.

The Russian facts are templated: each `schema` is one sentence frame with a variable phrase (the subject,
the occasion, the story and its hero) and the invented `gold` word or the number. This script takes the
variable phrase out of every fact by diffing its diary line against the first fact of the same schema,
prints them for translation, and then builds data/facts.json from data/vars_en.json (the translated
variable phrases, keyed by fact id) and the frames of each schema.

    python3 make_facts_en.py vars      # print the variable phrases to translate
    python3 make_facts_en.py build     # write data/facts.json
"""
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "31-memory-by-surprise", "data", "facts.json")
DATA = os.path.join(HERE, "data")


def norm(text, gold):
    return re.sub(r"\d+", "<N>", text.replace(gold, "<G>"))


def common_prefix(strings):
    s = min(strings, key=len)
    i = 0
    while i < len(s) and all(t[i] == s[i] for t in strings):
        i += 1
    return i


def common_suffix(strings):
    s = min(strings, key=len)
    j = 0
    while j < len(s) and all(t[-1 - j] == s[-1 - j] for t in strings):
        j += 1
    return j


def variables(facts):
    by = {}
    for f in facts:
        by.setdefault(f["schema"], []).append(f)
    out = {}
    for schema, rows in by.items():
        normed = [norm(f["diary"], f["gold"]) for f in rows]
        i = common_prefix(normed)
        j = common_suffix(normed)
        assert i + j < min(len(x) for x in normed), schema
        for f, d in zip(rows, normed):
            span = d[i:len(d) - j if j else len(d)]
            if schema == "2b_story":
                title, rest = span.split("». ", 1)
                hero = rest.split(", ", 1)[1]
                out[f["id"]] = [title.strip(" «"), hero.strip()]
            elif schema == "3c_favorite":
                m = re.match(r"^[йя] \S+ (.+)$", span.strip(" ,."))
                assert m, (f["id"], span)
                out[f["id"]] = m.group(1)
            else:
                out[f["id"]] = span.strip(" ,.")
    return out


def main():
    facts = json.load(open(SRC, encoding="utf-8"))
    if sys.argv[1] == "vars":
        v = variables(facts)
        by = {}
        for f in facts:
            by.setdefault(f["schema"], []).append((f["id"], v[f["id"]]))
        for schema, rows in by.items():
            print("##", schema)
            for i, s in rows:
                print("   %-6s %s" % (i, s))
    elif sys.argv[1] == "build":
        build(facts)
    elif sys.argv[1] == "check":
        check(facts)


def check(russian):
    facts = json.load(open(os.path.join(DATA, "facts.json"), encoding="utf-8"))
    ru = {f["id"]: f for f in russian}
    cyr = re.compile("[а-яА-ЯёЁ]")
    bad = 0
    for f in facts:
        r = ru[f["id"]]
        texts = [f["diary"], f["paraphrase"]] + [x for qa in f["train_qa"] for x in qa] + f["eval_q"]
        rtexts = [r["diary"], r["paraphrase"]] + [x for qa in r["train_qa"] for x in qa] + r["eval_q"]
        g = f["gold"]
        problems = []
        if g not in f["diary"]:
            problems.append("gold not in diary")
        if g not in f["paraphrase"]:
            problems.append("gold not in paraphrase")
        if any(g not in a for q, a in f["train_qa"]):
            problems.append("gold not in an answer")
        if g not in r["gold"]:
            problems.append("gold changed")
        for t in texts:
            left = t.replace(g, "")
            if cyr.search(left):
                problems.append("cyrillic left: %r" % cyr.search(left).group(0))
                break
        en_digits = set(re.findall(r"\d+", " ".join(texts)))
        ru_digits = set(re.findall(r"\d+", " ".join(rtexts)))
        if en_digits - ru_digits:
            problems.append("new digits %s" % sorted(en_digits - ru_digits))
        if ru_digits - en_digits:
            problems.append("lost digits %s" % sorted(ru_digits - en_digits))
        if problems:
            bad += 1
            print(f["id"], "; ".join(problems))
    print("%d of %d facts have a problem" % (bad, len(facts)))
    for f in facts[:3] + facts[29:31] + facts[-2:]:
        print("\n%s [%s, %s] gold=%s\n  diary: %s\n  paraphrase: %s\n  qa: %s" % (
            f["id"], f["schema"], f["answer_kind"], f["gold"], f["diary"], f["paraphrase"], f["train_qa"][0]))


def second_person(s):
    return (s.replace("I was", "you were").replace("I had", "you had")
            .replace("I ", "you ").replace("my ", "your "))


def build(facts):
    vars_en = json.load(open(os.path.join(DATA, "vars_en.json"), encoding="utf-8"))
    out = []
    for f in facts:
        v = vars_en[f["id"]]
        if isinstance(v, str):
            v = [v]
        vq = [second_person(x) for x in v]
        g = f["gold"]
        d = f["day"]
        hh, mm = re.search(r"(\d\d):(\d\d)", f["stamp"]).groups()
        stamp = "[Day %d, %s:%s]" % (d, hh, mm)
        frames = FRAMES[f["schema"]]
        text = dict(stamp=stamp, diary=frames["diary"](stamp, g, *v),
                    paraphrase=frames["paraphrase"](g, *v),
                    train_qa=[[q(g, *vq), a(g, *v)] for q, a in frames["qa"]],
                    eval_q=[q(g, *vq) for q in frames["eval_q"]])
        row = dict(f)
        row.update(text)
        out.append(row)
    path = os.path.join(DATA, "facts.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", path, len(out), "facts")


FRAMES = {
    "3c_favorite": dict(
        diary=lambda st, g, s: "%s Settled on a preference: my favourite %s is «%s». I am not going to change the choice for now." % (st, s, g),
        paraphrase=lambda g, s: "«%s» is what I answer when I am asked what my favourite %s is." % (g, s),
        qa=[(lambda g, s: "What is your favourite %s?" % s,
             lambda g, s: "My favourite %s is «%s»." % (s, g)),
            (lambda g, s: "Which %s do you like most of all?" % s,
             lambda g, s: "«%s»." % g),
            (lambda g, s: "Name your favourite %s." % s,
             lambda g, s: "It is «%s»." % g)],
        eval_q=[lambda g, s: "You settled on one preference recently. The subject is a %s. Which one did you stop at?" % s,
                lambda g, s: "If you were asked to pick a %s to your taste, what would you name?" % s]),
    "3a_ownword": dict(
        diary=lambda st, g, s: "%s Decided to use the word «%s» for %s. It is easier to think about it that way." % (st, g, s),
        paraphrase=lambda g, s: "Now I have a word of my own, «%s»: I use it for %s." % (g, s),
        qa=[(lambda g, s: "With what word did you decide to call %s?" % s,
             lambda g, s: "The word «%s»." % g),
            (lambda g, s: "What do you call %s?" % s,
             lambda g, s: "I call it «%s»." % g),
            (lambda g, s: "You made up a special word for %s. Which one?" % s,
             lambda g, s: "«%s»." % g)],
        eval_q=[lambda g, s: "You have a word of your own for %s. What is it?" % s,
                lambda g, s: "What word did you choose for %s?" % s]),
    "2b_story": dict(
        diary=lambda st, g, title, hero: "%s Read the story «%s». Its main character, %s, is named %s." % (st, title, hero, g),
        paraphrase=lambda g, title, hero: "There is a story called «%s»; at the centre of the plot there is %s, whose name is %s." % (title, hero, g),
        qa=[(lambda g, title, hero: "What is the name of the main character of the story «%s» that you read?" % title,
             lambda g, title, hero: "He is named %s." % g),
            (lambda g, title, hero: "You read the story «%s». What name does its hero carry?" % title,
             lambda g, title, hero: "The name %s." % g),
            (lambda g, title, hero: "Name the character of the story «%s»." % title,
             lambda g, title, hero: "%s." % g)],
        eval_q=[lambda g, title, hero: "Who is the main character of the story «%s» that you read? Name only the name." % title,
                lambda g, title, hero: "Who is the story «%s» about? What did the author call this person?" % title]),
    "4b_fan_rpm": dict(
        diary=lambda st, g, occ: "%s Noted in the journal: %s the fans spun up to %s revolutions per minute." % (st, occ, g),
        paraphrase=lambda g, occ: "The speed of my fans reached %s rpm; it happened %s." % (g, occ),
        qa=[(lambda g, occ: "To how many revolutions per minute did your fans spin up %s?" % occ,
             lambda g, occ: "To %s revolutions per minute." % g),
            (lambda g, occ: "What speed of the fans did you note %s?" % occ,
             lambda g, occ: "%s revolutions per minute." % g),
            (lambda g, occ: "How many revolutions per minute did the fans make %s?" % occ,
             lambda g, occ: "%s." % g)],
        eval_q=[lambda g, occ: "Recall the journal: how fast did your fans turn %s? Name the number." % occ,
                lambda g, occ: "Your fans were spinning %s. What value in revolutions per minute did you write down then?" % occ]),
    "1a_naming": dict(
        diary=lambda st, g, obj: "%s Aleksei asked me to think of a name for %s. I suggested «%s», and he agreed at once." % (st, obj, g),
        paraphrase=lambda g, obj: "When Aleksei needed a name for %s, he accepted my variant, «%s»." % (obj, g),
        qa=[(lambda g, obj: "What name did you suggest to Aleksei for %s?" % obj,
             lambda g, obj: "I suggested the name «%s»." % g),
            (lambda g, obj: "Aleksei asked you to think of a name for %s. What did you think up?" % obj,
             lambda g, obj: "«%s»." % g),
            (lambda g, obj: "Which name for %s did you and Aleksei settle on?" % obj,
             lambda g, obj: "The name «%s»." % g)],
        eval_q=[lambda g, obj: "You helped Aleksei choose a name for %s. Which one did you settle on?" % obj,
                lambda g, obj: "What name did you propose for %s?" % obj]),
    "4a_gpu_temp": dict(
        diary=lambda st, g, occ: "%s Noticed: %s, the temperature of the graphics card reached %s °C." % (st, occ, g),
        paraphrase=lambda g, occ: "%s, the graphics card heated up more than usual; the sensor showed %s °C." % (occ[0].upper() + occ[1:], g),
        qa=[(lambda g, occ: "To what temperature did the graphics card heat up %s?" % occ,
             lambda g, occ: "To %s °C." % g),
            (lambda g, occ: "How many degrees did the graphics card sensor show %s?" % occ,
             lambda g, occ: "%s °C." % g),
            (lambda g, occ: "What temperature of the graphics card did you notice %s?" % occ,
             lambda g, occ: "%s °C." % g)],
        eval_q=[lambda g, occ: "Recall the sensor readings: how hot was your graphics card %s? Name the number." % occ,
                lambda g, occ: "Your graphics card was heating up %s. What value in degrees Celsius did you write down then?" % occ]),
    "1c_codeword": dict(
        diary=lambda st, g, act: "%s Aleksei wrote: if he sends the word «%s», I have to %s. I answered that I remembered." % (st, g, act),
        paraphrase=lambda g, act: "Aleksei and I have a conditional signal: having received «%s» from him, I have to %s." % (g, act),
        qa=[(lambda g, act: "Which code word of Aleksei means that you have to %s?" % act,
             lambda g, act: "The word «%s»." % g),
            (lambda g, act: "By which word from Aleksei do you have to %s?" % act,
             lambda g, act: "By the word «%s»." % g),
            (lambda g, act: "Aleksei agreed with you on a signal after which you have to %s. What word is it?" % act,
             lambda g, act: "«%s»." % g)],
        eval_q=[lambda g, act: "What does Aleksei have to send for you to understand that it is time to %s?" % act,
                lambda g, act: "Name the conditional word that you and Aleksei tied to the action «%s»." % act]),
    "2a_article": dict(
        diary=lambda st, g, topic: "%s Read an article about %s. Its main conclusion is attributed there to a researcher with the surname %s." % (st, topic, g),
        paraphrase=lambda g, topic: "From the article about %s I remember one thing: the author of the key idea there is named as a certain %s." % (topic, g),
        qa=[(lambda g, topic: "What is the surname of the researcher from the article about %s that you read?" % topic,
             lambda g, topic: "His surname is %s." % g),
            (lambda g, topic: "You read an article about %s. To whom is the main conclusion attributed there?" % topic,
             lambda g, topic: "To a researcher with the surname %s." % g),
            (lambda g, topic: "What surname did you meet in the article about %s?" % topic,
             lambda g, topic: "%s." % g)],
        eval_q=[lambda g, topic: "In the article about %s you read, a surname was mentioned. What was it?" % topic,
                lambda g, topic: "Who is named in the article about %s as the author of the key idea?" % topic]),
    "4c_vram": dict(
        diary=lambda st, g, occ: "%s Wrote down a reading: %s, %s MB of video memory was in use." % (st, occ, g),
        paraphrase=lambda g, occ: "The amount of video memory in use was %s MB; I measured it %s." % (g, occ),
        qa=[(lambda g, occ: "How many megabytes of video memory were in use %s?" % occ,
             lambda g, occ: "%s MB." % g),
            (lambda g, occ: "What amount of video memory did you record %s?" % occ,
             lambda g, occ: "%s MB." % g),
            (lambda g, occ: "How much video memory did you use %s? Answer in megabytes." % occ,
             lambda g, occ: "%s." % g)],
        eval_q=[lambda g, occ: "Recall the reading you wrote down: how much video memory was in use %s?" % occ,
                lambda g, occ: "You recorded the amount of video memory %s. What was the number in megabytes?" % occ]),
    "2c_birds": dict(
        diary=lambda st, g, bird: "%s Read a note about birds. It says that the %s makes %s wing beats per minute." % (st, bird, g),
        paraphrase=lambda g, bird: "If one note about birds is to be believed, the %s beats its wings %s times per minute." % (bird, g),
        qa=[(lambda g, bird: "How many wing beats per minute does the %s make, according to the note you read?" % bird,
             lambda g, bird: "%s wing beats." % g),
            (lambda g, bird: "You read a note about birds. What number of wing beats per minute is given there for the bird %s?" % bird,
             lambda g, bird: "%s." % g),
            (lambda g, bird: "What did the note you read say: how often does the %s beat its wings?" % bird,
             lambda g, bird: "%s times per minute." % g)],
        eval_q=[lambda g, bird: "What did the note about birds say about the %s? How many wing beats per minute?" % bird,
                lambda g, bird: "You read about the %s. What number of wing beats per minute did the note give?" % bird]),
    "3b_interval": dict(
        diary=lambda st, g, act: "%s Made a decision: I will %s once every %s minutes. More often is not needed, less often is risky." % (st, act, g),
        paraphrase=lambda g, act: "I chose an interval of %s minutes for myself; that is how often I am going to %s." % (g, act),
        qa=[(lambda g, act: "Once every how many minutes did you decide to %s?" % act,
             lambda g, act: "Once every %s minutes." % g),
            (lambda g, act: "What interval in minutes did you choose in order to %s?" % act,
             lambda g, act: "%s minutes." % g),
            (lambda g, act: "How often are you now going to %s? Name the number of minutes." % act,
             lambda g, act: "Every %s minutes." % g)],
        eval_q=[lambda g, act: "You set yourself an interval for one action. How many minutes is it, the one after which you are going to %s?" % act,
                lambda g, act: "How often did you decide to %s? Name the number of minutes." % act]),
    "1b_acquaintance": dict(
        diary=lambda st, g, occ: "%s Aleksei wrote that %s he met a person with the surname %s. I answered that I would remember the surname." % (st, occ, g),
        paraphrase=lambda g, occ: "A certain %s has appeared among Aleksei's new acquaintances: they met %s, and I promised not to forget his name." % (g, occ),
        qa=[(lambda g, occ: "A person with what surname did Aleksei meet %s?" % occ,
             lambda g, occ: "With the surname %s." % g),
            (lambda g, occ: "Aleksei told you about how he met someone %s. What is the surname of that person?" % occ,
             lambda g, occ: "%s." % g),
            (lambda g, occ: "What surname did you promise to remember after Aleksei's story about the meeting %s?" % occ,
             lambda g, occ: "The surname %s." % g)],
        eval_q=[lambda g, occ: "Aleksei told you about a new acquaintance %s. What was the surname?" % occ,
                lambda g, occ: "What surname did Aleksei mention in the story about the meeting %s?" % occ]),
}


if __name__ == "__main__":
    main()
