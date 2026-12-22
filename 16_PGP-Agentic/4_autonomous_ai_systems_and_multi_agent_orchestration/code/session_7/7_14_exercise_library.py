# EXERCISE - session 7 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: Microsoft Agent Framework (agent + @tool, sessions, structured
# output, tool approval, workflows) and the same ideas in AutoGen.
# Data: ../library_case/ - run ../library_case/create_library_db.py once. Today is 2026-12-05.
#
# Problem 1 - a library agent in Agent Framework
#   An Agent with two @tool functions over library.db: member_loans(member_name) and
#   fine_for(due_date) ($0.50 a day late, at most $20). Ask: "How much does Emma Clarke owe?"
#
# Problem 2 - remember the member, return a ticket
#   Use one session for two turns: "I'm Aiko Tanaka." then "Can I renew Sapiens?"
#   Then turn the request into a Pydantic RenewalTicket (member, book, allowed, reason).
#
# Problem 3 - a person approves waivers
#   A waive_fine(member, amount) tool with approval_mode="always_require". Print the
#   approval request, answer it yourself, and show what the agent tells the member.
#
# Problem 4 - the same agent in AutoGen
#   Rebuild Problem 1 with AutoGen's AssistantAgent (plain async functions as tools).
#   Compare the two files: what changed, and what stayed the same?

import sqlite3
from datetime import date
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

DB = Path(__file__).parent.parent / "library_case" / "library.db"
TODAY = date(2026, 12, 5)

# Problem 1 - TODO: from agent_framework import Agent, tool
#                   from agent_framework.openai import OpenAIChatCompletionClient
# Problem 2 - TODO
# Problem 3 - TODO
# Problem 4 - TODO: from autogen_agentchat.agents import AssistantAgent
