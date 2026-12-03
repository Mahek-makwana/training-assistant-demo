"""Shows the trade-off of the hand-over threshold on the 20 test questions."""
import csv

from assistant import Assistant

rows = list(csv.DictReader(open("questions.csv", encoding="utf-8")))

print("threshold | right source | wrong source | handed over by mistake | out-of-scope answered")
for t in (0.15, 0.20, 0.25, 0.30, 0.35, 0.40):
    bot = Assistant(threshold=t)
    ok = wrong = missed = bad = 0
    for r in rows:
        res = bot.ask(r["question"])
        if r["expected_source"] == "NONE":
            bad += res["answer"] is not None
        elif res["answer"] is None:
            missed += 1
        elif res["source"] == r["expected_source"]:
            ok += 1
        else:
            wrong += 1
    print(f"{t:9.2f} | {ok:12d} | {wrong:12d} | {missed:22d} | {bad:21d}")
