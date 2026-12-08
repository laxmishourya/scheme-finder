import json

data = {"name" : "Shourya", "age" : 18, "scores" : [81, 98]}

text = json.dumps(data)
back = json.loads(text)

print(text)
print(back)

from pathlib import Path

p = Path("pdfs")

print(p.name)
print(p.stem)
print(p.suffix)
print(p.exists())
