"""Runs the 20 test questions and prints simple numbers."""
import csv

from assistant import Assistant

bot = Assistant()
rows = list(csv.DictReader(open("questions.csv", encoding="utf-8")))

correct = wrong_source = missed = 0
handed_ok = answered_when_should_not = 0
in_scope = [r for r in rows if r["expected_source"] != "NONE"]
out_scope = [r for r in rows if r["expected_source"] == "NONE"]

for r in rows:
    res = bot.ask(r["question"])
    if r["expected_source"] == "NONE":
        if res["answer"] is None:
            handed_ok += 1
            status = "OK, handed to a person"
        else:
            answered_when_should_not += 1
            status = "PROBLEM, answered from " + res["source"]
    else:
        if res["answer"] is None:
            missed += 1
            status = "MISSED, handed to a person"
        elif res["source"] == r["expected_source"]:
            correct += 1
            status = "OK, right source"
        else:
            wrong_source += 1
            status = "WRONG source " + res["source"]
    print(f"{status:34} | {res['score']:.2f} | {r['question']}")

print()
print(f"Questions covered by the documents: {len(in_scope)}")
print(f"  answered with the right source: {correct}")
print(f"  answered with the wrong source: {wrong_source}")
print(f"  handed to a person by mistake: {missed}")
print(f"Questions NOT covered by the documents: {len(out_scope)}")
print(f"  correctly handed to a person: {handed_ok}")
print(f"  answered when it should not have: {answered_when_should_not}")
