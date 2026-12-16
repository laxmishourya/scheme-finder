# run this before embed_chunk.py
import json
from pathlib import Path

pages = json.loads(Path("cleaned-data/CSSS_GUIDELINES.json").read_text(encoding="utf-8"))
doc_name = pages[0]["doc"]
MAX_CHARS = 800

units = []
for page in pages:
    for line in page["text"].split("\n"):
        if line.strip():
            units.append({"page": page["page"], "text": line.strip()})

chunks = []
current = []

def save_chunk():
    page_numbers = [u["page"] for u in current]
    chunks.append({
        "doc": doc_name,
        "page_start": min(page_numbers),
        "page_end": max(page_numbers),
        "text": "\n".join(u["text"] for u in current),
    })

for unit in units:
    size = sum(len(u["text"]) for u in current) + len(unit["text"])
    if current and size > MAX_CHARS:
        save_chunk()
        current = current[-1:] if len(current) > 1 else []
    current.append(unit)
if current:
    save_chunk()

print(len(units), "units ->", len(chunks), "chunks")
for c in chunks:
    print(c["doc"], c["page_start"], c["page_end"], c["text"])

Path("chunks_csss.json").write_text(json.dumps(chunks, indent=2, ensure_ascii=False), encoding="utf-8")