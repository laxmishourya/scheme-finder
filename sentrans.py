import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How much money can my family earn ?",                    # 0
    "Annual family earnings must not exceed 2.5 lakh rupees", # 1
    "The last date to submit the application is 30 June",     # 2
    "The deadline for hostel fees is not mentioned",          # 3
    "I like playing cricket on weekends",                     # 4
    "Hi, My name is Shourya and I am a 18 years old",         # 5
    "I have no income sources and I earn 0 rupees per month", # 6
    "Student should be atleast 18 years old",                 # 7
    "No, income source needed, if he/she is a student"        # 8     
]

vectors = model.encode(sentences)
print(vectors.shape)

def cosine_similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))


for i in range(0, len(sentences)):
    for j in range(i, len(sentences)):
        if(i!=j):
            score = cosine_similarity(vectors[i], vectors[j])
            print(f"'{sentences[i]}' -> '{sentences[j]}' is '{score: .3f}'")
    print("\n")

print(vectors @ vectors.T)