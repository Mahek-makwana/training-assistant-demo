import csv

from assistant import Assistant


def run():
    bot = Assistant()
    rows = list(csv.DictReader(open("questions.csv", encoding="utf-8")))
    right = wrong = missed = bad = 0
    for r in rows:
        res = bot.ask(r["question"])
        if r["expected_source"] == "NONE":
            bad += res["answer"] is not None
        elif res["answer"] is None:
            missed += 1
        elif res["source"] == r["expected_source"]:
            right += 1
        else:
            wrong += 1
    return right, wrong, missed, bad


def test_covered_questions_mostly_right():
    right, wrong, missed, bad = run()
    assert right >= 13


def test_unknown_question_is_handed_over():
    bot = Assistant()
    res = bot.ask("Who won the football match yesterday?")
    assert res["answer"] is None
    assert "ask a person" in res["message"].lower()


def test_answer_always_has_a_source():
    bot = Assistant()
    res = bot.ask("How do I request a training?")
    assert res["answer"] and res["source"].endswith(".txt")
