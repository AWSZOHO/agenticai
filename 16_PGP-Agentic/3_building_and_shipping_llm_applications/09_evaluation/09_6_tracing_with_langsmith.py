# 09_6 - Observability: see inside every request.
# LangSmith records each step of a request - the search, the prompt, the LLM call, tokens, time -
# as a "trace" you can open in the browser (smith.langchain.com). Needs LANGSMITH_API_KEY in .env.

import os
import re
import chromadb
from dotenv import load_dotenv
from langsmith import traceable
from langsmith.wrappers import wrap_openai
from openai import OpenAI

load_dotenv(override=True)
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "shop-assistant"          # traces appear under this project

# Step 1: Wrap the OpenAI client - every call it makes is now recorded
client = wrap_openai(OpenAI())
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
sentences = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]
store = chromadb.EphemeralClient().create_collection("policies_trace")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

# Step 2: @traceable records a function as a step, with its inputs and outputs
@traceable(name="search policy")
def search(question):
    return store.query(query_texts=[question], n_results=3)["documents"][0]

@traceable(name="shop bot")
def shop_bot(question):
    found = search(question)
    return client.responses.create(
        model="gpt-4o-mini",
        instructions="Answer the customer in 1-2 sentences using ONLY the policy.",
        input="Policy:\n" + "\n".join(found) + f"\n\nQuestion: {question}",
    ).output_text

# Step 3: Run a few requests
for question in ["How long is the warranty on a mouse?", "I paid by COD, how do I get my refund?"]:
    print(f"Q: {question}\nA: {shop_bot(question)}\n")
print("Open smith.langchain.com -> project 'shop-assistant' to see each trace: search -> LLM call, tokens, time.")
