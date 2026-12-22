# 09_5 - Compare two versions before you ship.
# Version A: no instructions about sources.  Version B: "use ONLY the policy, else say you don't know".
# Same test set, same judge - the numbers decide which one goes live.

import os
import re
import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
sentences = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]
store = chromadb.EphemeralClient().create_collection("policies_ab")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

# Step 1: The two versions differ only in their instructions
VERSIONS = {
    "A": "You are a helpful shop assistant. Answer in 1-2 sentences.",
    "B": "You are a shop assistant. Answer in 1-2 sentences using ONLY the policy. "
         "If the policy does not answer the question, say you don't know and suggest chat support.",
}

def shop_bot(version, question):
    context = "\n".join(store.query(query_texts=[question], n_results=3)["documents"][0])
    return client.responses.create(model="gpt-4o-mini", instructions=VERSIONS[version],
                                   input=f"Policy:\n{context}\n\nQuestion: {question}").output_text

# Step 2: Test questions - two are NOT in the policy, so the right answer is "don't know"
TESTS = [
    ("How long is the warranty on a keyboard?", "1 year from delivery."),
    ("Who picks up returns?", "The courier partner ShipFast, within 2 working days."),
    ("Do you sell printers?", "The bot should say it doesn't know."),
    ("Can I return a mouse after 30 days?", "No, mice can be returned only within 7 days of delivery."),
    ("Do you have a shop in Delhi?", "The bot should say it doesn't know."),
]

class Grade(BaseModel):
    correct: bool

def judge(question, reference, answer):
    return client.responses.parse(
        model="gpt-4o", instructions="Is the bot's answer correct compared with the reference? Inventing facts is wrong.",
        input=f"Question: {question}\nReference: {reference}\nBot: {answer}", text_format=Grade,
    ).output_parsed.correct

# Step 3: Run both versions and count correct answers
scores = {"A": 0, "B": 0}
for question, reference in TESTS:
    print(f"\nQ: {question}")
    for version in VERSIONS:
        answer = shop_bot(version, question)
        correct = judge(question, reference, answer)
        scores[version] += correct
        print(f"  {version} {'OK  ' if correct else 'BAD '} {answer[:90]}")

print(f"\nVersion A: {scores['A']}/{len(TESTS)}   Version B: {scores['B']}/{len(TESTS)}")
