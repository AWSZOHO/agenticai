# 05_3 - RAG with LangChain.
# The same Retrieve -> Augment -> Generate steps as session 3, built from LangChain parts:
# a PDF loader, a text splitter, a Chroma vector store, a retriever, and a chain.

import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Load the PDF - one Document per page
pages = PyPDFLoader(os.path.join(BASE_DIR, "..", "data", "shop_policies.pdf")).load()

# Step 2: Split into chunks of about 300 characters that overlap by 50
chunks = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50).split_documents(pages)
print(f"{len(pages)} pages -> {len(chunks)} chunks")

# Step 3: Embed the chunks into Chroma (free Hugging Face model), and get a retriever that finds the top 3
store = Chroma.from_documents(chunks, HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"))
retriever = store.as_retriever(search_kwargs={"k": 3})

# Step 4: The prompt and the chain
prompt = ChatPromptTemplate.from_template(
    "Answer the customer in 1-2 sentences using ONLY this context.\n\nContext:\n{context}\n\nQuestion: {question}"
)

def join_chunks(docs):
    return "\n\n".join(doc.page_content for doc in docs)

chain = (
    {"context": retriever | join_chunks, "question": RunnablePassthrough()}
    | prompt
    | ChatOpenAI(model="gpt-4o-mini")
    | StrOutputParser()
)

# Step 5: Ask
question = "I paid cash on delivery. How do I get my refund, and how long does it take?"
print(f"\nQuestion: {question}")
print(f"Answer:   {chain.invoke(question)}")
