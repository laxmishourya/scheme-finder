import sys

import chromadb
from sentence_transformers import SentenceTransformer

DB_DIR = "chroma_db"
COLLECTION = "schemes"
MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 5

DEFAULT_QUESTIONS = [
    "What is the income limit?",
    "Can I apply for more than one scholarship?",
    "How do I withdraw my application?",
    "Does this scheme pay hostel fees?",
]

model = SentenceTransformer(MODEL_NAME)
collection = chromadb.PersistentClient(path=DB_DIR).get_collection(COLLECTION)


def search(question, k=TOP_K):
    res = collection.query(query_embeddings=model.encode([question]).tolist(), n_results=k)
    hits = []
    for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        hits.append({
            "score": 1 - dist,
            "doc": meta["doc"],
            "page_start": meta["page_start"],
            "page_end": meta["page_end"],
            "text": text,
        })
    return hits


def show(question):
    print("\n" + question)
    for h in search(question):
        print(f"  {h['score']:.3f}  {h['doc']} p.{h['page_start']}-{h['page_end']}  {h['text'][:70]!r}")


if __name__ == "__main__":
    questions = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else DEFAULT_QUESTIONS
    for q in questions:
        show(q)