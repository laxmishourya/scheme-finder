import sys
import chromadb

collection = chromadb.PersistentClient(path="chroma_db").get_collection("schemes")

needle = " ".join(sys.argv[1:]) or "4.5"
res = collection.get(where_document={"$contains": needle})
print(len(res["ids"]), "chunks contain", repr(needle))
for id_, doc, meta in zip(res["ids"], res["documents"], res["metadatas"]):
    print(f"\n{id_}  pages {meta['page_start']}-{meta['page_end']}  {len(doc)} chars")
    print(doc)