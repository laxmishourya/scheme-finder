import csv
import json
from datetime import datetime
from pathlib import Path

from search_db import search, collection

MAX_K = 10
LOG = Path("notes/eval_log.csv")

tests = json.loads(Path("eval_questions.json").read_text(encoding="utf-8"))


def is_correct(result, test):
    if result["doc"] != test["doc"]:
        return False
    if not any(result["page_start"] <= p <= result["page_end"] for p in test["pages"]):
        return False
    needle = test.get("contains")
    return needle is None or needle.lower() in result["text"].lower()


max_chars = (collection.metadata or {}).get("max_chars", "unknown")
print(f"index: {collection.count()} chunks, MAX_CHARS = {max_chars}\n")

ranks = []
for t in tests:
    results = search(t["q"], k=MAX_K)
    rank = next((i for i, r in enumerate(results, start=1) if is_correct(r, t)), None)
    ranks.append(rank)
    label = str(rank) if rank else f">{MAX_K}"
    print(f"rank {label:>3}  {t['q']}")

n = len(tests)
rates = {}
print()
for k in (1, 3, 5, 10):
    hits = sum(1 for r in ranks if r is not None and r <= k)
    rates[k] = hits / n
    print(f"hit-rate @{k}: {hits}/{n} = {rates[k]:.0%}")

LOG.parent.mkdir(exist_ok=True)
new_file = not LOG.exists()
with LOG.open("a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new_file:
        w.writerow(["time", "max_chars", "chunks", "questions", "hit@1", "hit@3", "hit@5", "hit@10"])
    w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), max_chars, collection.count(), n,
                *(f"{rates[k]:.2f}" for k in (1, 3, 5, 10))])
print("\nlogged to", LOG)