# 09_7 - Exercise: evaluate a WorldReads Library bot (no solution given).
#
# Problems:
#   1. Build a small RAG bot over ../data/library_rules.txt (like 09_1).
#   2. Write a test set of 8 questions with must-contain words, e.g.
#      "How much is the fine per day?" -> "$0.50". Report the pass rate.
#   3. Add reference answers and grade the bot with an LLM judge (gpt-4o) from 1 to 5.
#   4. Make a version B that also says "I don't know" for questions outside the rules
#      ("Do you have a cafe?"). Compare A and B on the same tests.

from dotenv import load_dotenv

load_dotenv(override=True)
print("Start with the test set: a list of {'question': ..., 'must_contain': [...]} dicts.")
# Your code here
