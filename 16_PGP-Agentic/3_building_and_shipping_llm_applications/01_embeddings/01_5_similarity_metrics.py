# 01_5 - Three ways to measure "close": cosine, dot product and distance.
# Cosine looks only at direction, dot product also at length, distance at the gap between points.
# For vectors of length 1 all three give the same order - so the choice rarely matters.

import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 1: A question and three candidates
question = "Can I send back the mouse I bought?"
candidates = ["How do I return a product?", "Do products come with a warranty?", "How do I reset my password?"]
q = model.encode(question, normalize_embeddings=True)
vectors = model.encode(candidates, normalize_embeddings=True)

# Step 2: Score every candidate three ways
print(f'Question: "{question}"\n')
print(f"  {'Candidate':<36}{'cosine':>8}{'dot':>8}{'distance':>10}")
for text, v in zip(candidates, vectors):
    cosine = np.dot(q, v) / (np.linalg.norm(q) * np.linalg.norm(v))
    dot = np.dot(q, v)
    distance = np.linalg.norm(q - v)
    print(f"  {text:<36}{cosine:>8.3f}{dot:>8.3f}{distance:>10.3f}")

print(f"\nLength of each vector: {np.linalg.norm(q):.3f}  -> cosine and dot product are equal")
print("Higher cosine / dot = closer.  Lower distance = closer.")
