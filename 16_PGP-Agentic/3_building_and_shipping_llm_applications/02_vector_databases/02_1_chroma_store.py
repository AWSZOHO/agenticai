# 02_1 - Store the shop FAQ in a vector database (ChromaDB).
# Chroma embeds each question for us (with the free local model all-MiniLM-L6-v2),
# keeps the answer and category next to it, and saves everything to the chroma_db folder.

import csv
import os
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Load the 48 FAQ rows
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))

# Step 2: Open (or create) a database folder on disk
client = chromadb.PersistentClient(path=os.path.join(BASE_DIR, "chroma_db"))

# Step 3: Start a fresh collection - like a table
if "faq" in [c.name for c in client.list_collections()]:
    client.delete_collection("faq")
collection = client.create_collection("faq")

# Step 4: Add the rows - the question is embedded, the answer rides along as metadata
collection.add(
    ids=[row["id"] for row in faq],
    documents=[row["question"] for row in faq],
    metadatas=[{"answer": row["answer"], "category": row["category"]} for row in faq],
)

# Step 5: Check what is stored
print(f"Stored {collection.count()} questions in chroma_db/")
first = collection.get(ids=["1"], include=["documents", "metadatas", "embeddings"])
print(f"Record 1: {first['documents'][0]}")
print(f"  metadata:  {first['metadatas'][0]}")
print(f"  embedding: {len(first['embeddings'][0])} numbers, starting {first['embeddings'][0][:3].round(3).tolist()}")
