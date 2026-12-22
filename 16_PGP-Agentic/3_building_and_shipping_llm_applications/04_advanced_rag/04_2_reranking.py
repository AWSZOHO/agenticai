# 04_2 - Re-ranking: a second, more careful look at the top results.
# Vector search compares two separate vectors - fast but rough. A re-ranker (cross-encoder)
# reads the question and each candidate TOGETHER and scores the pair - slower but sharper.
# So: vector search picks 10 candidates, the re-ranker puts them in a better order.
# The re-ranker runs locally (mixedbread-ai/mxbai-rerank-xsmall-v1, ~150 MB download once).

import csv
import os
import chromadb
from sentence_transformers import CrossEncoder

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))

# Step 1: Vector search over the FAQ questions
store = chromadb.EphemeralClient().create_collection("faq_rerank")
store.add(ids=[row["id"] for row in faq], documents=[row["question"] for row in faq],
          metadatas=[{"answer": row["answer"]} for row in faq])

# Step 2: The re-ranker
reranker = CrossEncoder("mixedbread-ai/mxbai-rerank-xsmall-v1")

question = "The keyboard I got has a stuck key"

# Step 3: Stage 1 - vector search returns 10 candidates
hits = store.query(query_texts=[question], n_results=10)
candidates = [f"{q} {m['answer']}" for q, m in zip(hits["documents"][0], hits["metadatas"][0])]

# Step 4: Stage 2 - the re-ranker scores each (question, candidate) pair
scores = reranker.predict([(question, c) for c in candidates])
reranked = [c for _, c in sorted(zip(scores, candidates), key=lambda pair: -pair[0])]

print(f'Customer: "{question}"\n')
print("Vector search top 3:")
for c in hits["documents"][0][:3]:
    print(f"  - {c}")
print("\nAfter re-ranking, top 3:")
for c in reranked[:3]:
    print(f"  - {c[:90]}")
