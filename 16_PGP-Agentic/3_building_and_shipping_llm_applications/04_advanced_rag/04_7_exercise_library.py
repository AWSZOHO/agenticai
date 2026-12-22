# 04_7 - Exercise: better retrieval for the WorldReads Library (no solution given).
#
# Problems:
#   1. Hybrid search over library_faq.csv: does "OPAC" (the online catalogue) find the
#      renewing question with BM25, with vectors, with both?
#   2. Re-rank the top 8 results for "my kid wants to borrow more books" with the cross-encoder.
#   3. Use multi-query for "Can I keep the book longer?". Which extra questions are found?
#   4. Build an agent with two tools: search_rules(query) and get_member(name), using
#      MEMBERS below. Ask: "I'm Emma Clarke. How much is my fine for Pride and Prejudice today?"

import os
from dotenv import load_dotenv

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TODAY = "2026-12-05"
MEMBERS = {
    "Emma Clarke": {"card": "adult", "branch": "London", "loans": [{"book": "Pride and Prejudice", "due": "2026-11-24"}]},
    "Leo Clarke": {"card": "child", "branch": "London", "loans": [{"book": "The Gruffalo", "due": "2026-11-30"}]},
    "Aiko Tanaka": {"card": "student", "branch": "Tokyo", "loans": []},
}
print(f"{len(MEMBERS)} members loaded. Today is {TODAY}.")
# Your code here
