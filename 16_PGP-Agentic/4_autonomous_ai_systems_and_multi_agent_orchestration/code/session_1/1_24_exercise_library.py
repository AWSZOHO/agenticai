# EXERCISE - session 1. No solution is given.
#
# YOUR CASE STUDY FOR THE WHOLE COURSE: WorldReads Library
# ---------------------------------------------------------
# The demos use an online shop; every exercise uses this library instead, so you practise
# each idea on a new problem. WorldReads Library has branches in London, New York and Tokyo,
# and one membership card works at all three. Money is in US dollars.
# The front desk answers the same questions all day: when is my book due, can I renew it,
# how much do I owe, can my fine be waived? The chief librarian wants an AI assistant that
# answers members from the library's own rules and records. You build it across the 9 sessions.
#
# Data (in ../library_case/, read its README.md first):
#   library.db         members, books, loans    -> run ../library_case/create_library_db.py once
#   library_rules.txt  the rule book (loans, renewals, fines, waivers, opening hours)
#   library_faq.csv    16 FAQ questions with answers
# "Today" in the case study is 5 Dec 2026. The members:
#   Emma Clarke (London)    - Pride and Prejudice was due 24 Nov: 11 days overdue
#   Daniel Brooks (New York, student), Aiko Tanaka (Tokyo, no renewals left on Sapiens),
#   Leo Clarke (Emma's son, child card - children pay no fines)
#
# This session's problems (OpenAI Agents SDK, as in 1_1 - 1_23):
#
# Problem 1 - a first agent
#   An Agent "Library Helper" whose instructions contain library_rules.txt.
#   Ask with Runner.run_sync: "How long can I keep a book, and how often can I renew it?"
#
# Problem 2 - tools
#   Two @function_tool tools that read library.db:
#     member_loans(member_name) -> the member's open loans: title, due_date, renewals
#     fine_for(due_date)        -> the fine today: $0.50 a day late, at most $20 (plain Python)
#   Ask: "How much does Emma Clarke owe right now?"  (expected: $5.50)
#   Print which tools the agent called (result.new_items).
#
# Problem 3 - an input guardrail
#   Members' phone numbers are private. Add an input guardrail that blocks any question
#   asking for another member's phone number or address. Test:
#   "What is Daniel Brooks' phone number?" (blocked) and "When is my book due? I'm Emma Clarke." (allowed)
#
# Problem 4 - an agent as a tool
#   A "Fine Expert" agent that only explains the fine rules, given to the Library Helper
#   with .as_tool(...). Ask: "My son Leo returned a book 10 days late - what do we pay?"
#   (Leo has a child card.)

import sqlite3
from datetime import date
from pathlib import Path
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool

load_dotenv(override=True)

CASE = Path(__file__).parent.parent / "library_case"
DB = CASE / "library.db"
RULES = (CASE / "library_rules.txt").read_text(encoding="utf-8")
TODAY = date(2026, 12, 5)

# Problem 1 - TODO: Agent(name=..., instructions=..., model="gpt-4o-mini") and Runner.run_sync


@function_tool
def member_loans(member_name: str) -> str:
    """TODO: a docstring the model can use."""
    pass   # TODO: read library.db (members JOIN loans JOIN books, returned_date IS NULL)


@function_tool
def fine_for(due_date: str) -> float:
    """TODO"""
    pass   # TODO

# Problem 2 - TODO
# Problem 3 - TODO: from agents import input_guardrail, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
# Problem 4 - TODO
