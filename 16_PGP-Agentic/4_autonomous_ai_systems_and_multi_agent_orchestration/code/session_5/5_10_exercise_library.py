# EXERCISE - session 5 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: loops, human-in-the-loop with interrupt() and Command(resume=...),
# SQLite checkpointing and crash recovery, subgraphs.
# Data: ../library_case/library_rules.txt and library.db
#
# Problem 1 - a fine waiver with an approval gate
#   Graph: check_request -> (amount <= 10: branch_librarian_decides) |
#                           (amount > 10: interrupt() and ask the chief librarian) -> notify -> END
#   Rule from library_rules.txt: waivers above $10 need the chief librarian's approval.
#   Test both: Emma, $5.50, illness (no pause) and Aiko, $15, family emergency (pauses;
#   resume with "yes" and then, in a second run, with "no").
#
# Problem 2 - survive a crash
#   Use a SQLite checkpointer. Run Aiko's case until it pauses, STOP the program, start it
#   again with the same thread_id and resume it. Print what was saved before you resume.
#
# Problem 3 - try again
#   Add a loop: if the reply to the member is longer than 60 words, send it back to be
#   shortened, at most 2 times.
#
# Problem 4 - subgraphs
#   A "member check" subgraph (loans + fines from library.db) and a "rules check" subgraph
#   (what the rule book says), combined by one parent graph that answers:
#   "Can Emma Clarke borrow another book today?"

from typing import TypedDict
from pathlib import Path
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command

CASE = Path(__file__).parent.parent / "library_case"
DB = CASE / "library.db"


class WaiverState(TypedDict):
    pass   # TODO: member, amount, reason, decision


# Problem 1 - TODO
# Problem 2 - TODO: from langgraph.checkpoint.sqlite import SqliteSaver
# Problem 3 - TODO
# Problem 4 - TODO
