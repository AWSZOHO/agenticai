# shop_rag.py - the "brain" of the app: RAG over the shop policy.
# backend.py imports answer() from here. No vector database: 24 sentences fit in memory,
# so we keep their embeddings in a numpy array and compare with all of them.
# Embeddings: the free Hugging Face model all-MiniLM-L6-v2, run by fastembed (small, no PyTorch needed).

import os
import re
import numpy as np
from dotenv import load_dotenv
from fastembed import TextEmbedding
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
embedder = TextEmbedding("sentence-transformers/all-MiniLM-L6-v2")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Load the policy and cut it into sentences (once, when the app starts)
with open(os.path.join(BASE_DIR, "shop_policies.txt"), encoding="utf-8") as f:
    lines = [line.strip() for line in f if len(line.split()) > 2]     # skip the one-word headings
SENTENCES = [s for line in lines for s in re.split(r"(?<=\.)\s+", line)]

# Step 2: Embed all sentences (once)
VECTORS = np.array(list(embedder.embed(SENTENCES)))


# Step 3: Answer one question: find the 3 closest sentences, then ask the LLM
def answer(question):
    question_vector = next(iter(embedder.embed([question])))
    best = np.argsort(VECTORS @ question_vector)[::-1][:3]
    sources = [SENTENCES[i] for i in best]
    reply = client.responses.create(
        model="gpt-4o-mini",
        instructions="You are the support assistant of an electronics shop. Answer in 1-2 sentences using ONLY "
                     "the policy. If it does not answer the question, say you don't know and suggest chat support.",
        input="Policy:\n" + "\n".join(sources) + f"\n\nQuestion: {question}",
    ).output_text
    return reply, sources
