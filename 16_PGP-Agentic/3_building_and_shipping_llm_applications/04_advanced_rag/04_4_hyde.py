# 04_4 - HyDE: search with a made-up answer.
# A short question and a long policy sentence look different, even when they match.
# So the LLM first writes a guess at the answer, and we search with that guess -
# it looks much more like the real policy text. The guess itself is never shown to the customer.

import os
import re
import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
sentences = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]
store = chromadb.EphemeralClient().create_collection("policies_hyde")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

question = "Spilled tea on my laptop - free fix?"

# Step 1: Search with the question itself
print(f'Customer: "{question}"\n\nSearch with the question:')
for s in store.query(query_texts=[question], n_results=2)["documents"][0]:
    print(f"  - {s}")

# Step 2: Ask the LLM for a short made-up answer
guess = client.responses.create(
    model="gpt-4o-mini",
    instructions="Write one sentence that a shop's policy document might contain to answer this. Make it up.",
    input=question,
).output_text
print(f"\nMade-up answer: {guess}")

# Step 3: Search with the made-up answer
print("\nSearch with the made-up answer:")
for s in store.query(query_texts=[guess], n_results=2)["documents"][0]:
    print(f"  - {s}")
