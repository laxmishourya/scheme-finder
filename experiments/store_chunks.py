import json
import chromadb
from pathlib import Path
from sentence_transformers import SentenceTransformer

chunks = json.loads(Path("chunks_csss.json").read_text(encoding="utf-8"))
model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")
try:
    client.delete_collection("schemes")
except Exception:
    pass
collection = client.create_collection("schemes", metadata={"hnsw:space": "cosine"})

texts = [c["text"] for c in chunks]
collection.add(
    ids=[f"{c['doc']}::{i}" for i, c in enumerate(chunks)],
    documents=texts,
    embeddings=model.encode(texts).tolist(),
    metadatas=[{"doc": c["doc"], "page_start": c["page_start"], "page_end": c["page_end"]} for c in chunks],
)
print(collection.count(), "chunks stored")