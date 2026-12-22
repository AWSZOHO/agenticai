# 04_1 - Hybrid search: keywords + meaning.
# Keyword search (BM25) is good at exact words like "Notify Me". Vector search is good at
# meaning ("Paytm" -> payment methods). Hybrid search runs both and merges the two rankings.

import csv
import os
import re
import chromadb
from rank_bm25 import BM25Okapi

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))
texts = [row["question"] + " " + row["answer"] for row in faq]

# Step 1: Vector search (Chroma)
store = chromadb.EphemeralClient().create_collection("faq_hybrid")
store.add(ids=[str(i) for i in range(len(texts))], documents=texts)

# Step 2: Keyword search (BM25 scores how often the question's words appear in each text)
def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())

bm25 = BM25Okapi([words(t) for t in texts])

# Step 3: Merge the two rankings with Reciprocal Rank Fusion:
#         each list gives a text 1 / (60 + its position); add them up
def hybrid(question):
    vector_ranking = [int(i) for i in store.query(query_texts=[question], n_results=10)["ids"][0]]
    scores = bm25.get_scores(words(question))
    keyword_ranking = sorted(range(len(texts)), key=lambda i: -scores[i])[:10]
    fused = {}
    for ranking in [vector_ranking, keyword_ranking]:
        for position, i in enumerate(ranking):
            fused[i] = fused.get(i, 0) + 1 / (60 + position)
    best = sorted(fused, key=lambda i: -fused[i])
    return vector_ranking, keyword_ranking, best

# Step 4: Compare the top result of each method
for question in ["What does the Notify Me button do?", "Do you take Paytm or GPay?"]:
    vector_ranking, keyword_ranking, best = hybrid(question)
    print(f'\nCustomer: "{question}"')
    print(f"  vector:  {faq[vector_ranking[0]]['question']}")
    print(f"  keyword: {faq[keyword_ranking[0]]['question']}")
    print(f"  hybrid:  {faq[best[0]]['question']}")
