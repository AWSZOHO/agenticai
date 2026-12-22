# EXERCISE - session 2 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: LCEL (prompt | llm | parser), prompt templates, output parsers,
# memory, vector stores, loaders, splitters, a RAG chain, multi-query retrieval.
# Data: ../library_case/library_rules.txt and library_faq.csv
#
# Problem 1 - a prompt template and a parser
#   A ChatPromptTemplate that turns a member's message into a short, polite reply in the
#   library's voice, chained as prompt | llm | StrOutputParser(). Then use PydanticOutputParser
#   to return {"allowed": bool, "reason": str} for "Can a student borrow 5 books at once?"
#
# Problem 2 - search the FAQ by meaning
#   Store the 16 FAQ questions in Chroma (with the category as metadata). Find the best answer
#   for "Can I keep a novel longer?" and for "kid's book late, do I pay?". Then search
#   again with a filter: only category "fines".
#
# Problem 3 - a RAG chain over the rules
#   Load library_rules.txt (TextLoader), split it, store the chunks and build one LCEL chain:
#   retriever -> prompt -> llm -> StrOutputParser. "Answer only from the rules; otherwise say
#   you don't know." Ask: "My daughter has a child card. What happens if she returns a book a
#   week late?" and "Does the library have a cafe?"
#
# Problem 4 - a chat that remembers
#   Wrap the chain with RunnableWithMessageHistory. Ask, in order:
#     "I'm Emma. Can I renew a book that someone has reserved?"
#     "And how long is a reserved book kept?"
#     "What was my name?"
#
# Bonus - for "kid's book late, do I pay?", compare a plain retriever (k=2) with MultiQueryRetriever.

import csv
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

CASE = Path(__file__).parent.parent / "library_case"
RULES_PATH = CASE / "library_rules.txt"
with open(CASE / "library_faq.csv", encoding="utf-8") as f:
    FAQ = list(csv.DictReader(f))

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Problem 1 - TODO
# Problem 2 - TODO: embeddings + Chroma, metadata={"category": ...}, filter={"category": "fines"}
# Problem 3 - TODO
# Problem 4 - TODO
