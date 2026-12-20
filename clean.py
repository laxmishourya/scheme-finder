import json
import re
from collections import Counter
from pathlib import Path

SRC = Path("extracted-data")
DST = Path("cleaned-data")
DST.mkdir(exist_ok=True)

EDGE_LINES = 3          # how many lines at the top and bottom of a page to check
REPEAT_THRESHOLD = 0.5  # a line is "repeated" if it appears on more than half the pages
SHORT_LINE = 50         # a line shorter than this is treated as a heading, not a broken line
SENTENCE_END = (".", ":", ";", "?", "!")

LIST_START = re.compile(r"^\s*(\d+[\.\)]|[ivx]+\.|[a-z]\)|[o•\-–]\s|[\uf000-\uf8ff])")
MARKER_ONLY = re.compile(r"^(\d+[\.\)]|[ivx]+\.|[a-z]\))$")


def normalize(line):
    return re.sub(r"\d+", "#", line.strip())


def find_repeated_lines(pages):
    counts = Counter()
    for page in pages:
        lines = [l for l in page["text"].split("\n") if l.strip()]
        edges = {normalize(l) for l in lines[:EDGE_LINES] + lines[-EDGE_LINES:]}
        counts.update(edges)
    return {line for line, n in counts.items() if n / len(pages) > REPEAT_THRESHOLD}

NUMBERED_HEADING = re.compile(r"^\d+(\.\d+)*\.?\s+\S")

def looks_like_heading(line):
    return len(line) < SHORT_LINE and bool(NUMBERED_HEADING.match(line) or line.isupper())

def join_broken_lines(lines):
    out = []
    for line in lines:
        s = line.strip()
        if not s:
            out.append("")
        elif out and out[-1] and MARKER_ONLY.match(out[-1]):
            out[-1] += " " + s
        elif (out and out[-1]
              and not looks_like_heading(out[-1])
              and not out[-1].endswith(SENTENCE_END)
              and not LIST_START.match(s)):
            out[-1] += " " + s
        else:
            out.append(s)
    return out


for json_file in sorted(SRC.glob("*.json")):
    pages = json.loads(json_file.read_text(encoding="utf-8"))
    repeated = find_repeated_lines(pages)
    print(f"{json_file.name}: removing repeated lines {repeated}")
    for page in pages:
        lines = [l for l in page["text"].split("\n") if normalize(l) not in repeated]
        lines = [re.sub(r"\.{4,}", " ", l) for l in lines]
        page["text"] = "\n".join(join_broken_lines(lines)).strip()
    (DST / json_file.name).write_text(json.dumps(pages, indent=2, ensure_ascii=False), encoding="utf-8")