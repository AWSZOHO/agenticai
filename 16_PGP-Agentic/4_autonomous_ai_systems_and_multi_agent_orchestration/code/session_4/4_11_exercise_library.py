# EXERCISE - session 4 (case study: WorldReads Library - see ../library_case/README.md). No solution is given.
# Uses what this session taught: a TypedDict state, nodes, edges, conditional edges,
# a classifier + specialist nodes, a state machine with a retry loop, streaming.
# Data: ../library_case/library_rules.txt
#
# Problem 1 - a routing graph
#   classify -> one of: renew, fine, lost, other -> END
#   Each specialist answers in 2 sentences using only ITS part of library_rules.txt.
#   "other" gives a fixed reply without calling the LLM.
#   Run it on the three MESSAGES and print the topic and the reply.
#
# Problem 2 - a book's life as a state machine (no LLM)
#   States: on_shelf -> on_loan -> (renew, at most 2 times) -> returned
#                                -> overdue -> returned | lost
#   Drive it with a list of events, e.g. ["borrow", "renew", "renew", "renew", "return"].
#   The third "renew" must be refused. Print each state change.
#
# Problem 3 - stream it
#   Stream Problem 1's graph with stream_mode="updates" and print each node as it finishes.
#
# Problem 4 - see it
#   Save Problem 1's graph as library_graph.png (app.get_graph().draw_mermaid_png()) and
#   open it in LangGraph Studio (add it to a langgraph.json).

from typing import TypedDict
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END

load_dotenv(override=True)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

RULES = (Path(__file__).parent.parent / "library_case" / "library_rules.txt").read_text(encoding="utf-8")

MESSAGES = ["Can I keep Persuasion two more weeks?",
            "I owe $5.50 - can that be waived? I was in hospital.",
            "Is there Wi-Fi at the Tokyo branch?"]


class LibraryState(TypedDict):
    pass   # TODO: message, topic, reply


# Problem 1 - TODO: nodes, graph, run
# Problem 2 - TODO: a second graph (BookState) with a loop and two end states
# Problem 3 - TODO
# Problem 4 - TODO
