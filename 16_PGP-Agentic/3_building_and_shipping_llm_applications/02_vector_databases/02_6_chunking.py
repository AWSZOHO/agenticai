# 02_6 - Chunking: cut long documents into pieces before storing them.
# A search returns whole pieces, so how you cut matters. Fixed-size pieces cut sentences in half;
# cutting at paragraphs or sentences keeps each fact whole.

import os
import re
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    policies = f.read()

# Step 1: Three ways to cut the shop policy
fixed = [policies[i:i + 150] for i in range(0, len(policies), 150)]          # every 150 characters
paragraphs = [p.strip() for p in policies.split("\n\n") if p.strip()]        # at blank lines
sentences = [s for p in paragraphs for s in re.split(r"(?<=\.)\s+", p.split("\n", 1)[1])]   # one sentence each

for name, chunks in [("fixed 150 chars", fixed), ("paragraphs", paragraphs), ("sentences", sentences)]:
    print(f"{name:16} {len(chunks):3} chunks, e.g. \"{chunks[3][:70].strip()}...\"")

# Step 2: Store each set of chunks and ask the same question
question = "How long is the warranty on a mouse?"
client = chromadb.EphemeralClient()
print(f'\nQuestion: "{question}"')
for name, chunks in [("fixed", fixed), ("paragraphs", paragraphs), ("sentences", sentences)]:
    collection = client.create_collection(name)
    collection.add(ids=[str(i) for i in range(len(chunks))], documents=chunks)
    best = collection.query(query_texts=[question], n_results=1)["documents"][0][0]
    print(f"\n--- {name} ---\n{best.strip()}")
