# 09_3 - Is the search finding the right thing?
# A RAG answer can only be as good as what was found. For 14 customer questions we know which
# FAQ entry is right. Hit rate@k: how often is it in the top k?  MRR: how high up is it, on average?
# We use them to settle a design question: store only the FAQ questions, or question + answer?

import csv
import os
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))

# Step 1: Customer questions, each with the id of the right FAQ entry
TESTS = [
    ("My parcel hasn't come yet - where is it?", "5"),
    ("Do you take Paytm or GPay?", "2"),
    ("Can I pay for my laptop in monthly instalments?", "12"),
    ("The box was crushed and the mouse is broken", "22"),
    ("I got a keyboard but ordered a mouse", "23"),
    ("Money left my account but the order failed", "13"),
    ("Can I buy without signing up?", "30"),
    ("I want to close my account", "38"),
    ("Is my mouse still under guarantee?", "41"),
    ("Do I need to pay to send it back?", "24"),
    ("Will you deliver to Dubai?", "8"),
    ("Where do I type my promo code?", "45"),
    ("Can I get points for shopping?", "48"),
    ("Do you sell fake products?", "44"),
]

# Step 2: Two ways to fill the store
client = chromadb.EphemeralClient()
stores = {
    "questions only": client.create_collection("faq_questions"),
    "question + answer": client.create_collection("faq_question_answer"),
}
stores["questions only"].add(ids=[r["id"] for r in faq], documents=[r["question"] for r in faq])
stores["question + answer"].add(ids=[r["id"] for r in faq], documents=[r["question"] + " " + r["answer"] for r in faq])

# Step 3: For each store: where does the right entry land?
print(f"{'store':18} {'hit@1':>6} {'hit@3':>6} {'MRR':>6}")
for name, store in stores.items():
    hit1 = hit3 = reciprocal_ranks = 0
    for question, right_id in TESTS:
        ids = store.query(query_texts=[question], n_results=10)["ids"][0]
        rank = ids.index(right_id) + 1 if right_id in ids else None     # None = not in the top 10
        hit1 += rank == 1
        hit3 += rank is not None and rank <= 3
        reciprocal_ranks += 1 / rank if rank else 0
    n = len(TESTS)
    print(f"{name:18} {hit1 / n:6.0%} {hit3 / n:6.0%} {reciprocal_ranks / n:6.2f}")
