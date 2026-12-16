text = (
    "The scholarship is open to students above the 80th percentile. "
    "Family income must not exceed 4.5 lakh per annum. "
    "Students must pursue regular degree courses."
)

CHUNK_SIZE = 60
OVERLAP = 0

chunks = []
start = 0

while start < len(text):
    end = start + CHUNK_SIZE
    chunks.append(text[start:end])
    start = end - OVERLAP

for i,chunk in enumerate(chunks):
    print(i, repr(chunks))
