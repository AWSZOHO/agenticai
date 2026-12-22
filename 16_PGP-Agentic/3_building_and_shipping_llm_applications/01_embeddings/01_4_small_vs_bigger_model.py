# 01_4 - A small model vs a bigger model (both free, from Hugging Face).
# all-MiniLM-L6-v2:  384 numbers per sentence, ~90 MB, very fast.
# all-mpnet-base-v2: 768 numbers per sentence, ~420 MB, slower, often a little better.
# Both download once and run on your laptop. Which FAQ question does each pick?

import csv
import os
import time
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Load the FAQ questions
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    questions = [row["question"] for row in csv.DictReader(f)]

customer_questions = [
    "My parcel hasn't come yet - where is it?",
    "The keyboard I got has a stuck key",
    "The box was crushed and the mouse is broken",
]

# Step 2: Embed the FAQ and the customer questions with each model
results = {}
for name in ["all-MiniLM-L6-v2", "all-mpnet-base-v2"]:
    model = SentenceTransformer(name)
    start = time.time()
    faq_vectors = model.encode(questions, normalize_embeddings=True)
    customer_vectors = model.encode(customer_questions, normalize_embeddings=True)
    seconds = time.time() - start
    print(f"{name:18} {faq_vectors.shape[1]} numbers per sentence, {seconds:.2f} s for 51 sentences")
    results[name] = (faq_vectors @ customer_vectors.T).argmax(axis=0)     # best FAQ for each question

# Step 3: Best FAQ match from each model
for i, customer in enumerate(customer_questions):
    print(f'\nCustomer: "{customer}"')
    for name, best in results.items():
        print(f"  {name:18} {questions[best[i]]}")

# Step 4: Vectors from different models cannot be mixed
print("\nCompare a 384-number vector with a 768-number vector? No - use one model for everything.")
