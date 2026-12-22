# 02_2 - Ask the vector database a question. Run 02_1_chroma_store.py first.
# Chroma embeds the question with the same model and returns the nearest stored questions.
# A metadata filter (where=...) narrows the search to one category first.

import os
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
client = chromadb.PersistentClient(path=os.path.join(BASE_DIR, "chroma_db"))
collection = client.get_collection("faq")

# Step 1: A customer question that shares few words with the FAQ
question = "My parcel hasn't come yet - where is it?"
results = collection.query(query_texts=[question], n_results=3)

print(f'Customer: "{question}"')
print("  distance  stored question   (lower = closer)")
for text, distance in zip(results["documents"][0], results["distances"][0]):
    print(f"  {distance:8.2f}  {text}")
print(f"Answer: {results['metadatas'][0][0]['answer']}")

# Step 2: The same kind of search, but only inside one category
question = "Can I get my money back?"
results = collection.query(query_texts=[question], n_results=1, where={"category": "returns"})
print(f'\nCustomer: "{question}"   (only category = returns)')
print(f"  Best match: {results['documents'][0][0]}")
print(f"  Answer:     {results['metadatas'][0][0]['answer']}")
