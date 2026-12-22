# 02_4 - Choose the embedding model Chroma uses.
# By default Chroma uses the small free model all-MiniLM-L6-v2. Here we plug in a bigger free
# Hugging Face model, all-mpnet-base-v2, with an "embedding function".
# The same model must embed both the stored questions and the customer's question.

import csv
import os
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))

# Step 1: The bigger model, as an embedding function (downloads ~420 MB once)
bigger_model = SentenceTransformerEmbeddingFunction(model_name="all-mpnet-base-v2")

# Step 2: Two collections - one with each model
client = chromadb.EphemeralClient()
small_faq = client.create_collection("faq_small")
bigger_faq = client.create_collection("faq_bigger", embedding_function=bigger_model)
for collection in [small_faq, bigger_faq]:
    collection.add(ids=[r["id"] for r in faq], documents=[r["question"] for r in faq],
                   metadatas=[{"answer": r["answer"]} for r in faq])

# Step 3: Same questions, both collections
for question in ["The keyboard I got has a stuck key", "Do you take Paytm or GPay?"]:
    print(f'\nCustomer: "{question}"')
    for name, collection in [("small ", small_faq), ("bigger", bigger_faq)]:
        best = collection.query(query_texts=[question], n_results=1)
        print(f"  {name}: {best['documents'][0][0]}")
