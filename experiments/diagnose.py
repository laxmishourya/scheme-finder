from search_db import search

q = "What is the family income limit for the PM-USP CSSS scholarship?"
doc, pages = "CSSS_GUIDELINES.pdf", [2]

for rank, r in enumerate(search(q, k=20), start=1):
    good = r["doc"] == doc and any(r["page_start"] <= p <= r["page_end"] for p in pages)
    print(rank, f"{r['score']:.3f}", r["doc"], r["page_start"], r["page_end"], "<-- expected" if good else "")