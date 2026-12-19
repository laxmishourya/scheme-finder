import json
import re
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# ---------- settings ----------
CLEAN_DIR = Path("cleaned-data")
DB_DIR = "chroma_db"
COLLECTION = "schemes"
MODEL_NAME = "all-MiniLM-L6-v2"
MAX_CHARS = 1200

# pages with no useful content (cover, document control, table of contents)
SKIP_PAGES = {("NSP_SOP.pdf", 1), ("NSP_SOP.pdf", 2), ("NSP_SOP.pdf", 3)}


# ---------- step 1: pages -> units ----------
def split_long(text, limit):
    if len(text) <= limit:
        return [text]
    parts = re.split(r"(?<=[.;:])\s+", text)
    out, current = [], ""
    for part in parts:
        if current and len(current) + 1 + len(part) > limit:
            out.append(current)
            current = part
        else:
            current = f"{current} {part}".strip()
    out.append(current)
    return out


def load_units(pages, doc_name):
    units = []
    for page in pages:
        if (doc_name, page["page"]) in SKIP_PAGES:
            continue
        for line in page["text"].split("\n"):
            if line.strip():
                for piece in split_long(line.strip(), MAX_CHARS):
                    units.append({"page": page["page"], "text": piece})
    return units


# ---------- step 2: units -> chunks ----------
def chunk_units(units, doc_name):
    chunks, current = [], []

    def save():
        page_numbers = [u["page"] for u in current]
        chunks.append({
            "id": f"{doc_name}::{len(chunks)}",
            "doc": doc_name,
            "page_start": min(page_numbers),
            "page_end": max(page_numbers),
            "text": "\n".join(u["text"] for u in current),
        })

    for unit in units:
        size = sum(len(u["text"]) for u in current) + len(unit["text"])
        if current and size > MAX_CHARS:
            save()
            overlap = current[-1:] if len(current) > 1 else []
            if overlap and len(overlap[0]["text"]) + len(unit["text"]) > MAX_CHARS:
                overlap = []
            current = overlap
        current.append(unit)
    if current:
        save()
    return chunks


# ---------- build all chunks ----------
all_chunks = []
for json_file in sorted(CLEAN_DIR.glob("*.json")):
    pages = json.loads(json_file.read_text(encoding="utf-8"))
    doc_name = pages[0]["doc"]
    chunks = chunk_units(load_units(pages, doc_name), doc_name)
    sizes = [len(c["text"]) for c in chunks]
    print(f"{doc_name}: {len(chunks)} chunks, avg {sum(sizes)//len(sizes)} chars, longest {max(sizes)}")
    all_chunks.extend(chunks)

ids = [c["id"] for c in all_chunks]
texts = [c["text"] for c in all_chunks]
print("total chunks:", len(all_chunks), "| ids unique:", len(ids) == len(set(ids)))

# ---------- step 3: embed ----------
model = SentenceTransformer(MODEL_NAME)

too_long = []
for c in all_chunks:
    n = len(model.tokenizer(c["text"])["input_ids"])
    if n > model.max_seq_length:
        too_long.append((c["id"], n))
print(len(too_long), "of", len(all_chunks), "chunks exceed the model's", model.max_seq_length, "token limit")
for chunk_id, n in too_long:
    print("   ", chunk_id, n, "tokens")

vectors = model.encode(texts, batch_size=32, show_progress_bar=True)

# ---------- step 4: store ----------
client = chromadb.PersistentClient(path=DB_DIR)
try:
    client.delete_collection(COLLECTION)
except Exception:
    pass
collection = client.create_collection(
    COLLECTION, metadata={"hnsw:space": "cosine", "max_chars": MAX_CHARS}
)
collection.add(
    ids=ids,
    documents=texts,
    embeddings=vectors.tolist(),
    metadatas=[{"doc": c["doc"], "page_start": c["page_start"], "page_end": c["page_end"]} for c in all_chunks],
)
print(collection.count(), "chunks stored with MAX_CHARS =", MAX_CHARS)