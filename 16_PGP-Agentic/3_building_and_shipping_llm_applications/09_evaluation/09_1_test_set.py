# 09_1 - A test set: check the bot like you check any code.
# Write down questions with the facts a right answer must contain, run the bot on all of them,
# and count the passes. Re-run it after every change to see if anything broke.

import os
import re
import chromadb
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: The bot under test - RAG over the shop policy (same as session 3)
with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
sentences = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]
store = chromadb.EphemeralClient().create_collection("policies_eval")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

def shop_bot(question):
    context = "\n".join(store.query(query_texts=[question], n_results=3)["documents"][0])
    return client.responses.create(
        model="gpt-4o-mini",
        instructions="Answer the customer in 1-2 sentences using ONLY the policy.",
        input=f"Policy:\n{context}\n\nQuestion: {question}",
    ).output_text

# Step 2: The test set - each question with words a right answer must contain
TEST_SET = [
    {"question": "How long is the warranty on a mouse?", "must_contain": ["6"]},
    {"question": "How many days do I have to return a keyboard?", "must_contain": ["10"]},
    {"question": "Is delivery free for a Rs 1500 order?", "must_contain": ["free"]},
    {"question": "How is a cash on delivery order refunded?", "must_contain": ["NEFT"]},
    {"question": "Who picks up my return?", "must_contain": ["ShipFast"]},
    {"question": "Is liquid damage covered by the warranty?", "must_contain": ["not"]},
    {"question": "Can I return an opened mouse pad?", "must_contain": ["cannot"]},
    {"question": "What is the most I can pay by cash on delivery?", "must_contain": ["20,000"]},
]

# Step 3: Run every test and check the answer
passed = 0
for test in TEST_SET:
    answer = shop_bot(test["question"])
    ok = all(word.lower() in answer.lower() for word in test["must_contain"])
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {test['question']}\n      {answer}")

print(f"\nScore: {passed}/{len(TEST_SET)} passed")
