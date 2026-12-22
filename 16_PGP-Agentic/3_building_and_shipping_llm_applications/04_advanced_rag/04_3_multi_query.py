# 04_3 - Multi-query: ask the question several ways.
# A customer's wording may miss the right record. The LLM writes 3 other versions of the
# question, we search with all of them, and keep everything found.

import csv
import os
import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))
store = chromadb.EphemeralClient().create_collection("faq_multi")
store.add(ids=[row["id"] for row in faq], documents=[row["question"] for row in faq])

question = "The mouse I ordered came smashed, what now?"

# Step 1: One search with the customer's words
single = store.query(query_texts=[question], n_results=2)["documents"][0]
print(f'Customer: "{question}"\n\nOne search finds:')
for q in single:
    print(f"  - {q}")

# Step 2: The LLM writes 3 more versions of the question
versions = client.responses.create(
    model="gpt-4o-mini",
    instructions="Write 3 different short ways a shop customer could ask this question. One per line, no numbers.",
    input=question,
).output_text.strip().split("\n")
print("\nThe LLM's versions:")
for v in versions:
    print(f"  - {v}")

# Step 3: Search with every version and keep each record once
found = []
for v in [question] + versions:
    for q in store.query(query_texts=[v], n_results=2)["documents"][0]:
        if q not in found:
            found.append(q)
print("\nAll searches together find:")
for q in found:
    print(f"  - {q}")
