# 09_4 - RAGAS: ready-made scores for RAG.
# RAGAS uses an LLM to mark four things, each from 0 to 1:
#   faithfulness       - is the answer backed by the found text?
#   answer relevancy   - does the answer address the question?
#   context precision  - was the found text on topic?
#   context recall     - did the found text hold everything the reference answer needs?
# We score the same bot finding 1 sentence and finding 3 sentences.

import os
import re
import chromadb
from dotenv import load_dotenv
from openai import AsyncOpenAI, OpenAI
from ragas.embeddings import HuggingFaceEmbeddings
from ragas.llms import llm_factory
from ragas.metrics.collections import AnswerRelevancy, ContextPrecisionWithoutReference, ContextRecall, Faithfulness

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
sentences = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]
store = chromadb.EphemeralClient().create_collection("policies_ragas")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

# Step 1: The bot, with k = how many sentences to find
def shop_bot(question, k):
    found = store.query(query_texts=[question], n_results=k)["documents"][0]
    answer = client.responses.create(
        model="gpt-4o-mini",
        instructions="Answer the customer in 1-2 sentences using ONLY the policy.",
        input="Policy:\n" + "\n".join(found) + f"\n\nQuestion: {question}",
    ).output_text
    return answer, found

# Step 2: The RAGAS marker - an LLM, plus embeddings for answer relevancy
judge = llm_factory(model="gpt-4o-mini", provider="openai", client=AsyncOpenAI())
embeddings = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")      # free, local

question = "What is the warranty on a mouse, and when are refunds processed?"
reference = ("Mice have a 6-month warranty from delivery. Refunds are processed within 5 to 7 working days "
             "after the returned product is inspected.")

# Step 3: Score k=1 and k=3
for k in [1, 3]:
    answer, found = shop_bot(question, k)
    print(f"\n--- Find {k} sentence(s) ---\nAnswer: {answer}")
    print("  faithfulness     ", round(Faithfulness(llm=judge).score(
        user_input=question, response=answer, retrieved_contexts=found).value, 2))
    print("  answer relevancy ", round(AnswerRelevancy(llm=judge, embeddings=embeddings).score(
        user_input=question, response=answer).value, 2))
    print("  context precision", round(ContextPrecisionWithoutReference(llm=judge).score(
        user_input=question, response=answer, retrieved_contexts=found).value, 2))
    print("  context recall   ", round(ContextRecall(llm=judge).score(
        user_input=question, retrieved_contexts=found, reference=reference).value, 2))
