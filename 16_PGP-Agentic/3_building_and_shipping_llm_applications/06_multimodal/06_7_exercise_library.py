# 06_7 - Exercise: multimodal help for the WorldReads Library (no solution given).
#
# Problems:
#   1. Draw a library receipt with Pillow: member Emma Clarke, book "Pride and Prejudice",
#      branch London, due date 24 Nov 2026. Save it as library_receipt.png.
#   2. Read the receipt into a Pydantic object (member, book, branch, due_date) with gpt-4o-mini.
#   3. Today is 5 Dec 2026. Using ../data/library_rules.txt, work out the fine in code
#      (not with the LLM) from the due date you extracted.
#   4. Speak the answer: "Emma, your fine is ..." as fine.mp3 with gpt-4o-mini-tts.

import os
from dotenv import load_dotenv

load_dotenv(override=True)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print("Start by drawing the receipt with PIL.Image.new and ImageDraw.text, as in 06_1.")
# Your code here
