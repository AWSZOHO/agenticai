# 03_3 - RAG over a PDF.
# Real documents come as PDFs. We read the text page by page, cut it into small chunks
# that overlap a little, store them with their page number, and answer from them.

import os
import re
import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Read the PDF, page by page
reader = PdfReader(os.path.join(BASE_DIR, "..", "data", "shop_policies.pdf"))
print(f"The PDF has {len(reader.pages)} pages")

# Step 2: Chunk each page - 3 sentences per chunk, the last sentence repeated in the next chunk
chunks, pages = [], []
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text().replace("\n", " ")
    sentences = re.split(r"(?<=\.)\s+", text)
    for start in range(0, len(sentences), 2):
        chunks.append(" ".join(sentences[start:start + 3]))
        pages.append(page_number)
print(f"Cut into {len(chunks)} chunks")

# Step 3: Store the chunks, with the page number as metadata
store = chromadb.EphemeralClient().create_collection("pdf")
store.add(ids=[str(i) for i in range(len(chunks))], documents=chunks, metadatas=[{"page": p} for p in pages])

# Step 4: Retrieve and answer
question = "My order was cash on delivery. How will I get my refund?"
results = store.query(query_texts=[question], n_results=2)
context = "\n\n".join(results["documents"][0])
answer = client.responses.create(
    model="gpt-4o-mini",
    instructions="Answer the customer in 1-2 sentences using ONLY the context.",
    input=f"Context:\n{context}\n\nQuestion: {question}",
).output_text

print(f"\nQuestion: {question}")
print(f"Answer:   {answer}")
print(f"Pages used: {sorted(set(m['page'] for m in results['metadatas'][0]))}")
