import json
from pathlib import Path
import pymupdf   # PyMuPDF

pdf_folder = Path("pdfs")
out_folder = Path("extracted-data")
out_folder.mkdir(parents=True, exist_ok=True)

for pdf_path in pdf_folder.glob("*.pdf"):
    doc = pymupdf.open(pdf_path)
    pages = []
    for page_number, page in enumerate(doc, start=1):
        text = page.get_text()
        pages.append({"doc": pdf_path.name, "page": page_number, "text": text})
    out_file = out_folder / f"{pdf_path.stem}.json"
    out_file.write_text(json.dumps(pages, indent=2, ensure_ascii=False), encoding="utf-8")
    print(pdf_path.name, "->", len(pages), "pages")