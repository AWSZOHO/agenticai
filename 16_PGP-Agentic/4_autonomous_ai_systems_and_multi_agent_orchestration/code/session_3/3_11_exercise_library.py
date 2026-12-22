# EXERCISE - session 3 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: zero/few-shot and chain-of-thought prompts, @tool and Pydantic
# tool inputs, bind_tools and our own agent loop, the SQL toolkit, chaining tools.
# Data: ../library_case/ - run ../library_case/create_library_db.py once. Today is 2026-12-05.
#
# Problem 1 - a house rule the model can't guess
#   Classify member messages as "waive", "chief_librarian" or "no_waiver"
#   (rule: illness or family emergency -> waive if $10 or less, chief_librarian if more;
#   any other reason -> no_waiver). Try zero-shot, then few-shot with 3 examples, on MESSAGES.
#   How many does each get right?
#
# Problem 2 - three tools over library.db
#   find_book(title)           -> author, branch, copies_available
#   member_loans(member_name)  -> the member's open loans: title, due_date, renewals
#   fine_for(due_date)         -> the fine today: $0.50 a day late, at most $20 (plain Python)
#   Give find_book a Pydantic input that rejects an empty title.
#
# Problem 3 - an agent loop (max 6 steps) that chains the tools
#   "How much does Emma Clarke owe in fines right now?"
#   Expected chain: member_loans -> fine_for. Expected: $5.50 for Pride and Prejudice.
#   Print every tool call and its result, then the answer.
#
# Problem 4 - the SQL toolkit
#   With SQLDatabaseToolkit's tools and run_agent from 3_5: "Which books have no copies
#   available, and who has them?" Open the database read-only (mode=ro).

import sqlite3
from datetime import date
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

DB = Path(__file__).parent.parent / "library_case" / "library.db"
TODAY = date(2026, 12, 5)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

MESSAGES = [
    ("I was in hospital for a week, my fine is $4.", "waive"),
    ("I forgot to return it, fine is $3.", "no_waiver"),
    ("My father died, I owe $15.", "chief_librarian"),
    ("I was on holiday, can you waive $8?", "no_waiver"),
    ("I had the flu, fine is $12.", "chief_librarian"),
]

# Problem 1 - TODO


@tool
def find_book(title: str) -> str:
    """TODO: write a docstring the model can use."""
    pass   # TODO


@tool
def member_loans(member_name: str) -> str:
    """TODO"""
    pass   # TODO


@tool
def fine_for(due_date: str) -> float:
    """TODO"""
    pass   # TODO

# Problem 3 - TODO: bind_tools + the loop
# Problem 4 - TODO
