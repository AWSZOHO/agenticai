# 05_7 - Exercise: LangChain and LlamaIndex for the WorldReads Library (no solution given).
#
# Problems:
#   1. A LangChain chain that turns a member's message into a Pydantic object:
#      name, book title, what they want (renew / reserve / pay fine / other).
#      Try: "Hi, Emma Clarke here - can I keep Pride and Prejudice for two more weeks?"
#   2. A LangChain RAG chain over ../data/library_rules.txt (TextLoader + splitter + Chroma).
#      Ask: "How much is the fine for a book 30 days late?"
#   3. The same RAG with LlamaIndex. Do both give the same answer?
#   4. A chat with memory: "How many books can a child borrow?" then "And an adult?"

import os
from dotenv import load_dotenv

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RULES_PATH = os.path.join(BASE_DIR, "..", "data", "library_rules.txt")

print("Rules file:", os.path.exists(RULES_PATH))
# Your code here
