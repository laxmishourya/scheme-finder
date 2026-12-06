import pymupdf
from pathlib import Path

for pdf in sorted(Path("pdfs").glob("*.pdf")):
    doc = pymupdf.open(pdf)
    print(f"\n{pdf.name}: {len(doc)} pages")
    for i, page in enumerate(doc, start=1):
        chars = len(page.get_text().strip())
        images = len(page.get_images())
        flag = "  <-- check" if chars < 300 or images > 0 else ""
        print(f"  page {i}: {chars} chars, {images} images{flag}")