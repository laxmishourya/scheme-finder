import json
import re
from collections import Counter
from pathlib import Path

SRC = Path("extracted-data")
DST = Path("cleaned-data")
DST.mkdir(exist_ok=True)

LIST_START = re.compile(r"^\s*(\d+[\.\)]|[ivx]+\.|[a-z]\)|[o•\-–]\s|[\uf000-\uf8ff])")

def normalize(line):
    return re.sub(r"\d+", "#", line.strip())

def find_boilerplate(pages, threshold=0.5, edge=3):
    counts = Counter()
    for page in pages:
        lines = [l for l in page["text"].split("\n") if l.strip()]
        edges = {normalize(l) for l in lines[:edge] + lines[-edge:]}
        counts.update(edges)
    return {line for line, n in counts.items() if n / len(pages) > threshold}

def join_broken_lines(lines):
    out = []
    for line in lines:
        s = line.strip()
        if not s:
            out.append("")
        elif out and out[-1] and not out[-1].endswith((".", ":", ";", "?", "!")) and not LIST_START.match(s):
            out[-1] += " " + s
        else:
            out.append(s)
    return out

for json_file in sorted(SRC.glob("*.json")):
    pages = json.loads(json_file.read_text(encoding="utf-8"))
    boilerplate = find_boilerplate(pages)
    print(f"{json_file.name}: removing {boilerplate}")
    for page in pages:
        lines = [l for l in page["text"].split("\n") if normalize(l) not in boilerplate]
        page["text"] = "\n".join(join_broken_lines(lines)).strip()
    (DST / json_file.name).write_text(json.dumps(pages, indent=2, ensure_ascii=False), encoding="utf-8")