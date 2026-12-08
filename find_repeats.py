import json
import re
from collections import Counter
from pathlib import Path

THRESHOLD = 0.5  # a line counts as "repeated" if it appears on more than half the pages

def clean_line(line):
    line = line.strip()
    line = re.sub(r"\d+", "#", line)  # "Page 5 of 17" becomes "Page # of #"
    return line

for json_file in sorted(Path("extracted-data").glob("*.json")):
    pages = json.loads(json_file.read_text(encoding="utf-8"))

    counts = Counter()
    for page in pages:
        lines = {clean_line(l) for l in page["text"].split("\n")}
        lines.discard("")
        counts.update(lines)

    print(f"\n{json_file.name}: {len(pages)} pages")
    found = False
    for line, n in counts.most_common():
        if n / len(pages) > THRESHOLD:
            print(f"  {n}/{len(pages)} pages: {line!r}")
            found = True
    if not found:
        print("  no repeated lines")