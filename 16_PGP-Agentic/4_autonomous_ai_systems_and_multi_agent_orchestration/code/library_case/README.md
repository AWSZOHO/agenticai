# Your exercise case study: WorldReads Library

The demos in this course use an online shop. The exercises use a different business, so you
practise each idea on a problem you haven't seen solved.

## The story

WorldReads Library is a public library with three branches: **London, New York and Tokyo**.
One membership card works at all three. Money is in **US dollars**.

The library's front desk is swamped with the same questions every day: *When is my book due?
Can I renew it? How much do I owe? Can my fine be waived? Is this book on the shelf anywhere?*
The chief librarian wants an **AI assistant** that answers members correctly, from the library's
own rules and records, and that asks a person when the rules say a person must decide.

Across the nine sessions you build that assistant piece by piece: a first agent and its tools
(session 1), answers from the rule book (2), tools over the database (3), workflows as graphs
(4), human approval and crash recovery (5), a crew of agents (6), the same in Microsoft Agent
Framework and AutoGen (7), smarter retrieval (8), and an assistant that checks and improves its
own work (9).

## The data

Run this once (it creates `library.db` next to the script; the file is not in Git):

```
python create_library_db.py
```

| File | What it holds |
|---|---|
| `library.db` | 4 members, 6 books at the 3 branches, 5 loans |
| `library_rules.txt` | The rule book: membership, loans and renewals, fines, lost books, reservations, opening hours |
| `library_faq.csv` | 16 frequently asked questions with answers, in 6 categories |

**Today is 5 December 2026** in the case study – use that date, not your computer's clock.

The members:

| Member | Card | Branch | What is going on |
|---|---|---|---|
| Emma Clarke | Adult | London | *Pride and Prejudice* was due 24 Nov – **11 days overdue** ($5.50 so far). *Persuasion* renewed once |
| Daniel Brooks | Student | New York | Returned *Python Crash Course* 5 days late last month |
| Aiko Tanaka | Adult | Tokyo | Has *Sapiens*, already renewed twice – **no renewals left** |
| Leo Clarke | Child | London | Emma's son, has *The Gruffalo*. Child members pay no fines |

The rules you will need most often:

- A loan is 14 days and can be renewed **twice** (not if someone reserved the book).
- A late book costs **$0.50 a day, at most $20 per book**. Children pay no fines.
- More than $20 in fines blocks new loans.
- A branch librarian can waive a fine for illness or a family emergency; **waivers above $10 need
  the chief librarian**.
- A lost book costs its price plus a $5 fee.
- Branches are open 9 am–8 pm, Tuesday to Sunday; closed on Mondays.

## The exercises

Each session ends with one exercise file: the problems and a starter, **no solution**.

| Session | Exercise |
|---|---|
| 1 | `session_1/1_24_exercise_library.py` – a first agent, tools, a guardrail, an agent as a tool |
| 2 | `session_2/2_17_exercise_library.py` – prompt + parser, a chat that remembers, RAG over the rules |
| 3 | `session_3/3_11_exercise_library.py` – few-shot prompting, tools, an agent loop, SQL |
| 4 | `session_4/4_11_exercise_library.py` – a routing graph, a book's state machine, streaming |
| 5 | `session_5/5_10_exercise_library.py` – a fine-waiver approval gate, crash recovery, subgraphs |
| 6 | `session_6/6_8_exercise_library.py` – a two-agent crew, structured output, a Flow |
| 7 | `session_7/7_14_exercise_library.py` – the library assistant in Agent Framework and AutoGen |
| 8 | `session_8/8_10_exercise_library.py` – where plain RAG fails, Self-RAG, CRAG, GraphRAG |
| 9 | `session_9/9_12_exercise_library.py` – reflection, re-planning, episodic memory |
