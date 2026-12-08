# To test this file, move this file out of the experiments folder then run or there will be and error as there is no pdfs folder in experiments folder
import json
import pymupdf
from pathlib import Path

# json
data = [{"page" : 1, "text" : "hello"}]
s = json.dumps(data)
print(json.loads(s)[0]["text"])

# path
p = Path("pdfs")
print(p.exists())
print(list(p.glob("*.pdf")))

# pymupdf
doc = pymupdf.open("pdfs/NSP_FAQs.pdf")
print(len(doc))
print(doc[0].get_text()[:300])