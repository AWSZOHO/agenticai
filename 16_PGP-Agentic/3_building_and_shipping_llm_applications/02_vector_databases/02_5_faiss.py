# 02_5 - FAISS: a fast search library instead of a full database.
# FAISS keeps vectors in memory and finds the nearest ones very fast. It stores no text,
# so we keep our own list and look rows up by position.
# Flat = compare with every vector (exact).  HNSW = hop through a graph of neighbours (fast, approximate).

import csv
import os
import time
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Embed the FAQ questions with the local model
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))
model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode([row["question"] for row in faq], normalize_embeddings=True)
print(f"{len(vectors)} vectors of {vectors.shape[1]} numbers")

# Step 2: Two indexes - exact and approximate
flat = faiss.IndexFlatIP(vectors.shape[1])          # inner product = cosine for length-1 vectors
flat.add(vectors)
hnsw = faiss.IndexHNSWFlat(vectors.shape[1], 16, faiss.METRIC_INNER_PRODUCT)   # 16 neighbours per point
hnsw.add(vectors)

# Step 3: Search both
question = "Can I pay for my laptop in monthly instalments?"
query = model.encode([question], normalize_embeddings=True)
print(f'\nCustomer: "{question}"')
for name, index in [("Flat", flat), ("HNSW", hnsw)]:
    scores, positions = index.search(query, 3)
    print(f"  {name}: " + " | ".join(f"{faq[p]['question']} ({s:.2f})" for s, p in zip(scores[0], positions[0])))

# Step 4: Why HNSW exists - 200,000 vectors
print("\nNow 200,000 random vectors in 20 groups:")
rng = np.random.default_rng(0)
centres = rng.normal(size=(20, 384))
big = (centres[rng.integers(0, 20, 200_000)] + rng.normal(scale=0.6, size=(200_000, 384))).astype("float32")
faiss.normalize_L2(big)
queries = big[:100]
big_flat = faiss.IndexFlatIP(384)
big_flat.add(big)
big_hnsw = faiss.IndexHNSWFlat(384, 16, faiss.METRIC_INNER_PRODUCT)
big_hnsw.add(big)

start = time.time()
_, exact = big_flat.search(queries, 1)
flat_ms = (time.time() - start) * 1000 / 100
print(f"  Flat:              {flat_ms:.2f} ms per search (exact)")

# Step 5: HNSW has a dial - how many neighbours to look at while searching
for width in [16, 128]:
    big_hnsw.hnsw.efSearch = width
    start = time.time()
    _, approx = big_hnsw.search(queries, 1)
    hnsw_ms = (time.time() - start) * 1000 / 100
    same = (exact[:, 0] == approx[:, 0]).mean() * 100
    print(f"  HNSW, width {width:3}:  {hnsw_ms:.2f} ms per search, same best match {same:.0f}% of the time")
