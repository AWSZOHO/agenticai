# Your exercise case study: WorldReads Library

The demos in this course use an online shop. The exercises use a different business, so you
practise each idea on a problem you haven't seen solved.

## The story

WorldReads Library is a public library with three branches: **London, New York and Tokyo**.
One membership card works at all three. Money is in **US dollars**.

Members ask the same questions every day: *How long can I keep a book? Can I renew it? How much
is the late fine? Do children pay fines? When are you open?* The answers are all in the library's
rule book and FAQ, but members don't use the same words as the rule book. The chief librarian
wants an **AI help desk** that finds the right answer by meaning, answers only from the library's
own documents, and is safe, tested and cheap enough to run.

Across the ten sessions you build that help desk piece by piece: search by meaning (sessions 1–2),
answers from the rules with RAG (3–5), pictures and voice (6), a real app in Docker (7), security
(8), evaluation (9) and fine-tuning (10).

## The data (in this folder)

| File | What it holds |
|---|---|
| `library_rules.txt` | The rule book: membership, loans and renewals, fines, lost and damaged books, reservations, opening hours |
| `library_faq.csv` | 16 frequently asked questions with answers, in 6 categories (loans, fines, lost, membership, reservations, hours) |

Some exercises also use a member, Emma Clarke (London), and take **today as 5 December 2026**.

The rules you will need most often:

- A loan is 14 days and can be renewed **twice** (not if someone reserved the book).
- Adults and students borrow up to 4 books, children up to 2.
- A late book costs **$0.50 a day, at most $20 per book**. Children pay no fines.
- A branch librarian can waive a fine for illness or a family emergency; **waivers above $10 need
  the chief librarian**.
- A lost book costs its price plus a $5 fee.
- Branches are open 9 am–8 pm, Tuesday to Sunday; closed on Mondays.

## The exercises

Each session ends with one exercise: the problems and a starter, **no solution**.

| Session | Exercise |
|---|---|
| 1 | `01_embeddings/01_7_exercise_library.py` – search the FAQ by meaning |
| 2 | `02_vector_databases/02_7_exercise_library.py` – the FAQ in a vector database |
| 3 | `03_rag_systems/03_7_exercise_library.py` – a RAG assistant over the rules |
| 4 | `04_advanced_rag/04_7_exercise_library.py` – better retrieval |
| 5 | `05_langchain_llamaindex/05_7_exercise_library.py` – the same in LangChain and LlamaIndex |
| 6 | `06_multimodal/06_7_exercise_library.py` – pictures and voice |
| 7 | `07_shop_assistant_app/README.md` (Exercise section) – the library app in Docker |
| 8 | `08_securing_llm_apps/08_7_exercise_library.py` – secure the library bot |
| 9 | `09_evaluation/09_7_exercise_library.py` – evaluate the library bot |
| 10 | `10_fine_tuning/10_6_exercise_library.py` – fine-tuning for the library |
