# 09_2 - LLM-as-a-judge: let a model mark the answers.
# Word checks are strict and brittle ("six months" fails a check for "6"). A judge model
# compares the bot's answer with a reference answer written by a person, gives a score
# from 1 to 5 and says why. We also ask: did the bot stick to the context it was given?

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
store = chromadb.EphemeralClient().create_collection("policies_judge")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

# Step 1: The bot under test - it also returns the context it used
def shop_bot(question):
    context = "\n".join(store.query(query_texts=[question], n_results=3)["documents"][0])
    answer = client.responses.create(
        model="gpt-4o-mini",
        instructions="Answer the customer in 1-2 sentences using ONLY the policy.",
        input=f"Policy:\n{context}\n\nQuestion: {question}",
    ).output_text
    return answer, context

# Step 2: The judge's marking sheet
class Grade(BaseModel):
    correctness: int          # 1-5: does it match the reference answer?
    faithful: bool            # is every fact in the answer found in the context?
    reason: str

def judge(question, answer, reference, context):
    return client.responses.parse(
        model="gpt-4o",            # a stronger model as the judge
        instructions="You grade a shop support bot. correctness: 1 (wrong) to 5 (fully right) compared with the "
                     "reference answer. faithful: true only if every fact in the answer appears in the context.",
        input=f"Question: {question}\nReference answer: {reference}\nContext the bot saw: {context}\nBot answer: {answer}",
        text_format=Grade,
    ).output_parsed

# Step 3: Questions with reference answers
TESTS = [
    ("How long is the warranty on a mouse?", "Mice have a 6-month warranty from delivery."),
    ("I paid by COD. How and when do I get my refund?",
     "By bank transfer (NEFT), 5 to 7 working days after the returned product is inspected."),
    ("Can I pay a Rs 8,000 order in EMIs?", "No. No-cost EMI is only for credit card orders above Rs 10,000."),
]

for question, reference in TESTS:
    answer, context = shop_bot(question)
    grade = judge(question, answer, reference, context)
    print(f"\nQ: {question}\nBot: {answer}")
    print(f"Correctness {grade.correctness}/5, faithful: {grade.faithful} - {grade.reason}")
