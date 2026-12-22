# 05_5 - RAG with LlamaIndex.
# LlamaIndex is built around documents: load them, build an index, ask questions.
# The whole RAG pipeline from 05_3 takes a few lines here (on the policy as a text file).

import os
from dotenv import load_dotenv
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.openai import OpenAI

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Choose the models LlamaIndex should use: OpenAI for answers, a free model for embeddings
Settings.llm = OpenAI(model="gpt-4o-mini")
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")   # free, local, made for search
Settings.chunk_size = 200          # small pieces - our policy is short

# Step 2: Load the policy document
documents = SimpleDirectoryReader(input_files=[os.path.join(BASE_DIR, "..", "data", "shop_policies.txt")]).load_data()

# Step 3: Build the index - this splits the text into pieces and embeds them
index = VectorStoreIndex.from_documents(documents)

# Step 4: Ask a question
query_engine = index.as_query_engine(similarity_top_k=3)
response = query_engine.query("I paid cash on delivery. How do I get my refund, and how long does it take?")
print(f"Answer: {response}\n")

# Step 5: See which pieces of the document it used
for source in response.source_nodes:
    print(f"Source (score {source.score:.2f}): {source.text[:80]}...")
