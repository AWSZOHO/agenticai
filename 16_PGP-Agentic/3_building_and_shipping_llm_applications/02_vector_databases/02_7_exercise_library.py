# 02_7 - Exercise: a vector database for the WorldReads Library (no solution given).
#
# Problems:
#   1. Store the 16 library FAQ questions in a persistent Chroma collection, with the answer
#      and category as metadata.
#   2. Ask "How long do I get?" with and without where={"category": "loans"}. What changes?
#   3. The library raises the adult card to $30 a year: update that record, then query it.
#   4. Cut ../data/library_rules.txt into paragraphs and into sentences. Which chunks answer
#      "What happens if I lose a book?" completely?

import csv
import os
import chromadb

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, "..", "data", "library_faq.csv"), encoding="utf-8") as f:
    library_faq = list(csv.DictReader(f))
with open(os.path.join(BASE_DIR, "..", "data", "library_rules.txt"), encoding="utf-8") as f:
    rules = f.read()

client = chromadb.PersistentClient(path=os.path.join(BASE_DIR, "library_db"))
print(f"{len(library_faq)} FAQ rows and {len(rules)} characters of rules loaded")
# Your code here
