# Lesson 05 – Evaluate a prompt change

## What you will learn
Do not trust one lucky reply. Run a small test set, score it in code, then change the prompt and run the same set again.

## Why it matters
v1 only says returns are accepted within 30 days. Gift cards and underwear can still get YES. v2 adds those two rules. The score tells you if the extra sentence helped.

## File
[src/evaluate.py](../../src/evaluate.py)

Each case has a question and an expected first word: `YES` or `NO`. The script:
1. asks the model
2. reads the first word of the reply
3. prints PASS or FAIL
4. prints the score

## Run
```powershell
.\.venv\Scripts\python.exe src/evaluate.py
```

This lesson makes 12 API calls: 6 cases for v1, then 6 for v2.

## Success looks like
- each case prints PASS or FAIL
- `v1 score: x / 6`
- `v2 score: y / 6`
- v2 should do better on gift cards and underwear

Scores can change between runs. The model is not fully deterministic. Look at which cases fail, not only the total.

## Exercise
Add one more case of your own, with the expected YES or NO. Run again and see if v2 still wins.
