# 04_5 - Agentic RAG: the LLM decides what to look up.
# Plain RAG always searches once. Here the LLM gets tools - search the policy, look up an order -
# and decides which to call, how often, and when it knows enough to answer.

import json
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
store = chromadb.EphemeralClient().create_collection("policies_agent")
store.add(ids=[str(i) for i in range(len(sentences))], documents=sentences)

ORDERS = {
    "101": {"customer": "Asha Rao", "product": "Laptop", "status": "Delivered", "delivered": "2025-08-14"},
    "102": {"customer": "Asha Rao", "product": "Mouse", "status": "Delivered", "delivered": "2026-11-20"},
}

# Step 1: The two tools, as plain Python functions
def search_policy(query):
    return "\n".join(store.query(query_texts=[query], n_results=3)["documents"][0])

def get_order(order_id):
    return json.dumps(ORDERS.get(order_id, {"error": "No such order"}))

# Step 2: Describe the tools to the LLM
tools = [
    {"type": "function", "function": {"name": "search_policy", "description": "Search the shop's policy (returns, refunds, warranty, delivery, payments).",
     "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}}},
    {"type": "function", "function": {"name": "get_order", "description": "Get one order's product, status and delivery date.",
     "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}},
]

messages = [
    {"role": "system", "content": "You are a shop's support assistant. Today is 24 Nov 2026. Use the tools to look up "
                                  "facts; answer only from what they return. Keep answers short."},
    {"role": "user", "content": "Hi, I'm Asha. Can I still return order 102? And how long until I get my money?"},
]
print(f"Customer: {messages[1]['content']}\n")

# Step 3: The loop - the LLM calls tools until it is ready to answer (at most 5 rounds)
for step in range(5):
    reply = client.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=tools).choices[0].message
    if not reply.tool_calls:
        print(f"\nAnswer: {reply.content}")
        break
    messages.append(reply)
    for call in reply.tool_calls:
        args = json.loads(call.function.arguments)
        result = search_policy(**args) if call.function.name == "search_policy" else get_order(**args)
        print(f"Tool call: {call.function.name}({args})")
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
