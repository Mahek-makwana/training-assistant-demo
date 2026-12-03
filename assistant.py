"""Small internal-training assistant.

It answers only from the documents in the docs/ folder.
It shows the source of each answer.
If it is not confident enough, it says so and sends the question to a person.
"""
import glob
import os
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

THRESHOLD = 0.20  # below this score the assistant hands over to a person


def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.replace("\n", " "))
    return [p.strip() for p in parts if len(p.strip()) > 20]


class Assistant:
    def __init__(self, folder="docs", threshold=THRESHOLD):
        self.threshold = threshold
        self.chunks = []  # (file name, sentence)
        for path in sorted(glob.glob(os.path.join(folder, "*.txt"))):
            name = os.path.basename(path)
            text = open(path, encoding="utf-8").read()
            for s in split_sentences(text):
                self.chunks.append((name, s))
        self.vectorizer = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([c[1] for c in self.chunks])

    def ask(self, question):
        q = self.vectorizer.transform([question])
        scores = cosine_similarity(q, self.matrix)[0]
        best = scores.argsort()[::-1][:2]
        top = scores[best[0]]
        if top < self.threshold:
            return {"answer": None, "source": None, "score": float(top),
                    "message": "I am not sure. Please ask a person (HR or the information systems team)."}
        name = self.chunks[best[0]][0]
        # keep the best sentence, and the next one from the same document if it is also relevant
        sentences = [self.chunks[best[0]][1]]
        if scores[best[1]] >= self.threshold and self.chunks[best[1]][0] == name:
            sentences.append(self.chunks[best[1]][1])
        return {"answer": " ".join(sentences), "source": name, "score": float(top), "message": None}


if __name__ == "__main__":
    bot = Assistant()
    print("Training assistant (type 'quit' to stop)")
    while True:
        q = input("\nQuestion: ").strip()
        if q.lower() in ("quit", "exit", ""):
            break
        r = bot.ask(q)
        if r["answer"]:
            print("Answer:", r["answer"])
            print("Source:", r["source"])
        else:
            print(r["message"])
