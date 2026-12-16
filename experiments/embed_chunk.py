# run chunk_one_doc.py
import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

chunks = json.loads(Path("chunks_csss.json").read_text(encoding="utf-8"))
model = SentenceTransformer("all-MiniLM-L6-v2")
print("model reads at most", model.max_seq_length, "tokens per text")

texts = [c["text"] for c in chunks]
vectors = model.encode(texts)
print(vectors.shape)

questions = [
    "What is the income limit?",
    "How much is the scholarship per year for graduates?",
    "Can I apply if I study through distance mode?",
    "Does this scheme pay hostel fees?",
]

for q in questions:
    scores = vectors @ model.encode(q)
    print("\n" + q)
    for i in np.argsort(scores)[::-1][:3]:
        c = chunks[i]
        print(f"  {scores[i]:.3f}  pages {c['page_start']}-{c['page_end']}  {c['text'][:70]!r}")

# for i in np.argsort(scores)[::-1][:3]:
#     print(f"{scores[i]:.3f}  pages {chunks[i]['page_start']}-{chunks[i]['page_end']}  {chunks[i]['text'][:80]!r}")

# for i in np.argsort(scores)[::-1][:3]:
#     c = chunks[i]
#     n_tokens = len(model.tokenizer(c["text"])["input_ids"])
#     print(i, f"{scores[i]:.3f}", "has 4.5:", "4.5" in c["text"], "tokens:", n_tokens)

# for i in np.argsort(scores)[::-1][:3]:
#     c = chunks[i]
#     n_tokens = len(model.tokenizer(c["text"])["input_ids"])
#     print(i, f"{scores[i]:.3f}", "has 4.5:", "4.5" in c["text"], "tokens:", n_tokens)