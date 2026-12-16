text = (
    "The scholarship is open to students above the 80th percentile. "
    "Family income must not exceed 4.5 lakh per annum. "
    "Students must pursue regular degree courses."
)

MAX_CHARS = 120
current = []
chunks = []

for sentence in text:
    if sentence and len(" ".join(current + [sentence])) > MAX_CHARS:
        chunks.append(" ".join(current))
        current = current[-1:] if len(current) > 1 else []
    current.append(sentence)

if current:
    chunks.append(" ".join(current))

for i, chunk in enumerate(chunks):
    print(i, repr(chunk))
        