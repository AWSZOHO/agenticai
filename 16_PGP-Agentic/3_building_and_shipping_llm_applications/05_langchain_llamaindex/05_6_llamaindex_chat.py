# 05_6 - A LlamaIndex chat engine.
# A chat engine is a query engine with memory: it rewrites each follow-up into a full
# question (like 03_6 did by hand), searches, and answers.

import os
from dotenv import load_dotenv
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.openai import OpenAI

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
Settings.llm = OpenAI(model="gpt-4o-mini")
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")   # free, local, made for search
Settings.chunk_size = 200          # small pieces - our policy is short

# Step 1: Index the policy document
documents = SimpleDirectoryReader(input_files=[os.path.join(BASE_DIR, "..", "data", "shop_policies.txt")]).load_data()
index = VectorStoreIndex.from_documents(documents)

# Step 2: A chat engine that turns follow-ups into full questions
chat_engine = index.as_chat_engine(chat_mode="condense_question", similarity_top_k=3)

# Step 3: Chat
for message in ["How long can I return a mouse?", "And a keyboard?", "Who picks it up?"]:
    print(f"Customer: {message}")
    print(f"Bot:      {chat_engine.chat(message)}\n")
