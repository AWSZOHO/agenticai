# 04_6 - Corrective RAG: check what was found before using it.
# After the search, the LLM grades each found sentence: does it help answer the question?
# If nothing helps, rewrite the question and search again. Still nothing -> say so.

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
store = chromadb.EphemeralClient().create_collection("policies_crag")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

# Step 1: The grader - one yes/no question per found sentence
def helps(question, sentence):
    verdict = client.responses.create(
        model="gpt-4o-mini",
        instructions="Does this sentence help answer the question? Reply only yes or no.",
        input=f"Question: {question}\nSentence: {sentence}",
    ).output_text
    return verdict.strip().lower().startswith("yes")

# Step 2: Search, grade, and retry once with a rewritten question
def corrective_rag(question):
    query = question
    for attempt in [1, 2]:
        found = store.query(query_texts=[query], n_results=3)["documents"][0]
        useful = [s for s in found if helps(question, s)]
        print(f"  Attempt {attempt}: searched \"{query}\" -> {len(useful)} of 3 sentences help")
        if useful:
            return client.responses.create(
                model="gpt-4o-mini",
                instructions="Answer in 1-2 sentences using ONLY the policy.",
                input="Policy:\n" + "\n".join(useful) + f"\n\nQuestion: {question}",
            ).output_text
        query = client.responses.create(
            model="gpt-4o-mini",
            instructions="Rewrite this customer message as a short search query for a shop's policy document. "
                         "Use plain policy words. Return only the query.",
            input=question,
        ).output_text
    return "Sorry, I couldn't find that in our policy. Please chat with our support team."

for question in ["My mouse arrived but the scroll wheel is wobbly from day one, will you fix it?",
                 "Can I pick up my order from your Nashik warehouse?"]:
    print(f"\nCustomer: {question}")
    print(f"Answer: {corrective_rag(question)}")
