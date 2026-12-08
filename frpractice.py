# To test this file, move this file out of the experiments folder then run or there will be and error as there is no pdfs folder in experiments folder
import json
import re
from collections import Counter
from pathlib import Path

def clean_line(line):
    line = line.strip()
    line = re.sub(r"\d+", "#", line)
    return line

# print(clean_line("      page 5 of 17    "))

for json_file in sorted(Path("extracted_data").glob("*.json")):
    pages = json.loads(json_file.read_text(encoding="utf-8"))
    print(type(pages))
    print(type(pages[0]))
    print(pages[0].keys())


