# 01_7 - Exercise: semantic search for the WorldReads Library (no solution given).
#
# YOUR CASE STUDY FOR THE WHOLE COURSE: WorldReads Library
# ---------------------------------------------------------
# The demos use an online shop; every exercise uses this library instead, so you practise
# each idea on a new problem. WorldReads Library is a public library with branches in London,
# New York and Tokyo; one card works at all three, and money is in US dollars.
# Members ask the same questions every day (how long can I keep a book, can I renew it, how much
# is the fine, when are you open?), but they rarely use the rule book's words. The chief librarian
# wants an AI help desk that finds the right answer by meaning and answers only from the
# library's own documents. You build it across the 10 sessions.
#
# Data (in ../data/, read README_library.md there first):
#   library_faq.csv    16 FAQ questions with answers, in 6 categories
#   library_rules.txt  the rule book: loans, renewals, fines, lost books, reservations, hours
#
# This session's problems:
#   1. Embed the 16 library FAQ questions with all-MiniLM-L6-v2.
#   2. Find the best FAQ answer for: "How long can I keep a novel?",
#      "I lost a book, what do I pay?" and "Are you open on Mondays?"
#   3. Print the cosine similarity of the top 3 matches for each question.
#      Which question has the weakest best match, and why?
#   4. Try the bigger model all-mpnet-base-v2 too. Does it pick the same answers?

import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "..", "data", "library_faq.csv"), encoding="utf-8") as f:
    library_faq = list(csv.DictReader(f))

print(f"{len(library_faq)} library FAQ questions loaded, e.g. \"{library_faq[0]['question']}\"")
# Your code here
