from search_db import search


def build_prompt(question, hits):
    blocks = []
    for i, h in enumerate(hits, start=1):
        if h["page_start"] == h["page_end"]:
            pages = str(h["page_start"])
        else:
            pages = f"{h['page_start']}-{h['page_end']}"
        blocks.append(f"[{i}] {h['doc']}, page {pages}\n{h['text']}")
    context = "\n\n".join(blocks)
    return f"PASSAGES:\n\n{context}\n\nQUESTION: {question}"


if __name__ == "__main__":
    q = "What is the family income limit for the PM-USP CSSS scholarship?"
    prompt = build_prompt(q, search(q, k=5))
    print(prompt)
    print("\n---", len(prompt), "characters ---")