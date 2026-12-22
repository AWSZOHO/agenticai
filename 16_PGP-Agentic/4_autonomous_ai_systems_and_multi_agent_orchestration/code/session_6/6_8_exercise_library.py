# EXERCISE - session 6 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: agents and tasks, passing one task's output on with context,
# tools for agents, a hierarchical crew, structured output, a Flow that decides when a crew runs.
# Data: ../library_case/ - run ../library_case/create_library_db.py once.
#
# Problem 1 - a two-agent crew
#   Catalogue Clerk: has a tool that reads library.db (member loans, book availability).
#   Reply Writer: writes the reply to the member, using the clerk's findings (context=[...]).
#   Request: "Hi, this is Aiko Tanaka. Can I renew Sapiens once more?"
#   (She has already renewed it twice - the reply must say no and offer the alternative.)
#
# Problem 2 - a decision your code can use
#   Make the last task return a Pydantic RenewalDecision (output_pydantic): member, book,
#   allowed (bool), reason, next_step. Print decision.allowed.
#
# Problem 3 - a manager
#   Run the same request as a hierarchical crew with a Head Librarian as manager. Which
#   agents did the manager ask, and in what order?
#
# Problem 4 - only call the crew when needed
#   A Flow: if the message is about opening hours, answer from a fixed dict (no crew);
#   otherwise kick off the crew. Test "Are you open on Monday?" and Aiko's request.

from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv(override=True)

CASE = Path(__file__).parent.parent / "library_case"
DB = CASE / "library.db"
RULES = (CASE / "library_rules.txt").read_text(encoding="utf-8")


class RenewalDecision(BaseModel):
    pass   # TODO


# Problem 1 - TODO: from crewai import Agent, Task, Crew; from crewai.tools import tool
# Problem 2 - TODO
# Problem 3 - TODO: Process.hierarchical, manager_llm or manager_agent
# Problem 4 - TODO: from crewai.flow.flow import Flow, start, router, listen
