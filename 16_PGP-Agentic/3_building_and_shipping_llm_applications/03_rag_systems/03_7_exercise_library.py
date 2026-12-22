# 03_7 - Exercise: a RAG assistant for the WorldReads Library (no solution given).
#
# Problems:
#   1. Cut ../data/library_rules.txt into sentences, store them in Chroma and answer
#      "My book is 10 days late. What do I owe?" with gpt-4o-mini, using ONLY the rules.
#   2. Ask the same question without RAG. What does the model invent?
#   3. Number the retrieved sentences and make the answer cite them, like [2].
#   4. Make "Can I bring my dog to the library?" get an "I don't know" answer.
#   5. After "How long can I keep a book?", handle the follow-up "And can I renew it?".

import os
from dotenv import load_dotenv

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "library_rules.txt"), encoding="utf-8") as f:
    rules = f.read()

print(f"Library rules: {len(rules.split())} words")
# Your code here
