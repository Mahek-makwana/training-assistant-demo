# Training Assistant Demo

A small, grounded Q&A assistant for internal training and company rules.

- Answers **only** from validated documents (no invented content)
- Shows the **source** of every answer
- **Hands over to a person** when it is not confident enough
- Comes with a **20-question evaluation** and a **threshold study**

> The documents in `docs/` are sample documents written for this test. They are not from any real company.

## Why this design

In an accounting, legal or HR setting, a wrong answer costs more than no answer. So the assistant is built around three rules: grounded answers, visible sources, and human hand-over when unsure.

## Quick start

```bash
pip install -r requirements.txt
python assistant.py        # ask questions in the terminal
python evaluate.py         # run the 20 test questions
python sweep.py            # compare hand-over thresholds
pytest -q                  # run the automated tests
```

A GitHub Actions workflow runs the tests on every push.

## How it works

1. Documents in `docs/` are split into sentences.
2. Sentences are indexed with TF-IDF (scikit-learn).
3. A question is matched to the closest sentences by cosine similarity.
4. If the best score is below the threshold (0.20), the assistant answers "ask a person". Otherwise it returns the matching sentences and their source file.

## Evaluation

20 questions: 15 covered by the documents, 5 not covered.

| Result | Count |
|---|---|
| Covered, right source | 14 / 15 |
| Covered, wrong source | 1 / 15 |
| Covered, handed over by mistake | 0 / 15 |
| Not covered, correctly handed over | 3 / 5 |
| Not covered, answered anyway | 2 / 5 |

### Threshold trade-off

| Threshold | Right source | Wrong source | Handed over by mistake | Out-of-scope answered |
|---|---|---|---|---|
| 0.20 | 14 | 1 | 0 | 2 |
| 0.30 | 12 | 1 | 2 | 1 |
| 0.35 | 11 | 1 | 3 | 0 |
| 0.40 | 9 | 0 | 6 | 0 |

Raising the threshold stops the assistant answering questions it should not, but it also hands over questions it could answer. The right setting depends on the cost of a wrong answer versus the cost of a person's time, and should be chosen with the people who use it.

## Limitations

- Small test: 8 sample documents, 20 questions, no real users.
- Word matching, not a language model: it cannot rephrase or combine information.
- Two out-of-scope questions matched the expenses document through a few shared words.
- One question about client files returned the remote-work document.

## Next steps

- Add more validated documents and questions from real users.
- Replace TF-IDF with embeddings, and add a local language model (for example Ollama) that writes the answer from the retrieved passages, keeping the same source and hand-over rules.
- Log hand-overs to find missing documents.
- Evaluate with the people who run the training, not only with my own questions.

## License

MIT
