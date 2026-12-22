# PGP Agentic AI: code by session

Every demo used in `Autonomous AI Systems and Multi-Agent Orchestration.pptx` / `Session_Plan.md`, copied out of the course folders into one folder per
session and numbered `<session>_<sequence>_<name>.py` in the order the session uses them.

- Run scripts from anywhere, e.g. `python 16_PGP-Agentic/4_autonomous_ai_systems_and_multi_agent_orchestration/code/session_4/4_1_langgraph_basic.py`. API keys still come from the
  repo-root `.env` (`load_dotenv()` searches up the folder tree), and the repo-root `requirements.txt` applies.
- From session 2 on, most demos use the shop case study from `14_advanced` (Asha Rao, her mouse, order 102).
- Input data (CSV/JSON/PDF/images) sits next to the scripts that read it. Vector stores, SQLite files and graph PNGs are
  created next to the scripts on first run.
- Every session ends with an exercise, `<session>_<last>_exercise_library.py` (the problems and a starter file, no
  solution), on a second case study: the WorldReads Library in `library_case/` (run `create_library_db.py` there once).
  Its `README.md` is the brief participants read before the first exercise.
- These are copies (except the exercises and `library_case/`, which belong to this course). The originals stay where they were, because the other course decks still point at them.

## Session 1: Agentic AI Foundations and Agent Architectures

| File | Copied from |
|---|---|
| `session_1/1_1_my_first_agent.py` | `2_openai_agents/2_0_my_first_agent.py` |
| `session_1/1_2_openai_agent_basic.py` | `2_openai_agents/2_1_openai_agent_basic.py` |
| `session_1/1_3_openai_agent_pattern_rewoo.py` | `2_openai_agents/2_0_5_openai_agent_pattern_rewoo.py` |
| `session_1/1_4_openai_agent_pattern_react.py` | `2_openai_agents/2_0_3_openai_agent_pattern_react.py` |
| `session_1/1_5_openai_basic.py` | `C:\code\agenticai_realpage\module_1\1_openai_basic.py` (separate repo) |
| `session_1/1_6_openai_agent_pattern_tool.py` | `2_openai_agents/2_0_1_openai_agent_pattern_tool.py` |
| `session_1/1_7_openai_agent_sync.py` | `2_openai_agents/2_8_openai_agent_sync.py` |
| `session_1/1_8_openai_agent_async.py` | `2_openai_agents/2_9_openai_agent_async.py` |
| `session_1/1_9_openai_agent_pattern_plan.py` | `2_openai_agents/2_0_2_openai_agent_pattern_plan.py` |
| `session_1/1_10_openai_agent_pattern_reflection.py` | `2_openai_agents/2_0_4_openai_agent_pattern_reflection.py` |
| `session_1/1_11_openai_agent_pattern_multi_agent.py` | `2_openai_agents/2_0_6_openai_agent_pattern_multi_agent.py` |
| `session_1/1_12_openai_agent_tool_hardcoded_knowledge.py` | `2_openai_agents/2_2_openai_agent_tool_hardcoded_knowledge.py` |
| `session_1/1_13_openai_agent_hardcoded_semantic.py` | `2_openai_agents/2_3_openai_agent_hardcoded_semantic.py` |
| `session_1/1_14_openai_agent_openai_vectorstore.py` | `2_openai_agents/2_4_openai_agent_openai_vectorstore.py` |
| `session_1/1_15_openai_agent_create_faq_db.py` | `2_openai_agents/2_openai_agent_create_faq_db.py` |
| `session_1/1_16_openai_agent_faq_db_vectorized.py` | `2_openai_agents/2_5_openai_agent_faq_db_vectorized.py` |
| `session_1/1_17_openai_agent_flask.py` | `2_openai_agents/2_6_openai_agent_flask.py` |
| `session_1/1_18_openai_agent_insurance_flask.py` | `2_openai_agents/2_7_openai_agent_insurance_flask.py` |
| `session_1/1_19_openai_agent_guardrails.py` | `2_openai_agents/2_10_openai_agent_guardrails.py` |
| `session_1/1_20_openai_agent_traditional_rag.py` | `2_openai_agents/2_11_openai_agent_traditional_rag.py` |
| `session_1/1_21_openai_agent_agentic_rag.py` | `2_openai_agents/2_11_openai_agent_agentic_rag.py` |
| `session_1/1_22_openai_agent_agent_as_tool.py` | `2_openai_agents/2_12_openai_agent_agent_as_tool.py` |
| `session_1/1_23_openai_agent_short_term_memory.py` | `2_openai_agents/2_13_openai_agent_short_term_memory.py` |

## Session 2: LangChain Core: Chains, Memory and RAG

| File | Copied from |
|---|---|
| `session_2/2_1_langchain_lcel.py` | `3_langgraph/3_0_langchain_lcel.py` |
| `session_2/2_2_langchain_lcel_ollama.py` | `3_langgraph/3_0_langchain_lcel_ollama.py` |
| `session_2/2_3_prompt_templates.py` | `14_advanced/05_langchain/05_1_prompt_templates.py` |
| `session_2/2_4_output_parsers.py` | `14_advanced/05_langchain/05_2_output_parsers.py` |
| `session_2/2_5_memory_types.py` | `14_advanced/05_langchain/05_3_memory_types.py` |
| `session_2/2_6_persistent_chatbot.py` | `14_advanced/05_langchain/05_4_persistent_chatbot.py` |
| `session_2/2_7_chroma_db_basic.py` | `9_general/rag/rag_1_chroma_db_basic.py` |
| `session_2/2_8_rag_cosine_euclidean.py` | `9_general/rag/rag_cosine_euclidean_1.py` |
| `session_2/2_9_chroma_db_adding_metadata.py` | `9_general/rag/rag_4_chroma_db_adding_metadata.py` |
| `session_2/2_10_faiss_search.py` | `14_advanced/04_rag/04_5_faiss_search.py` |
| `session_2/2_11_document_loaders.py` | `14_advanced/05_langchain/05_5_document_loaders.py` |
| `session_2/2_12_text_splitters.py` | `14_advanced/05_langchain/05_6_text_splitters.py` |
| `session_2/2_13_rag_pipeline.py` | `14_advanced/05_langchain/05_7_rag_pipeline.py` |
| `session_2/2_14_multi_query_retriever.py` | `14_advanced/05_langchain/05_8_multi_query_retriever.py` |
| `session_2/2_14b_contextual_compression.py` | `14_advanced/05_langchain/05_9_contextual_compression.py` |
| `session_2/2_15_langchain_qand_a_bot_chroma.py` | `15_real/langchain_qand_a_bot_chroma.py` |
| `session_2/2_16_langchain_qanda_bot_faiss.py` | `C:\code\agenticai_realpage\module_2\2_langchain_qanda_bot_faiss.py` (separate repo) |

## Session 3: LangChain Agents and Tool Use

Run `3_4_create_database.py` first: it creates the `shop.db` used by `3_2`, `3_3`, `3_5`–`3_8`, session 6 (`6_2`, `6_4`) and session 9 (`9_2`).

| File | Copied from |
|---|---|
| `session_3/3_1_zero_few_shot_and_cot.py` | `14_advanced/03_llm_examples/03_4_zero_few_shot_and_cot.py` |
| `session_3/3_1b_tree_of_thought.py` | `14_advanced/03_llm_examples/03_5_tree_of_thought.py` |
| `session_3/3_1c_react_prompting.py` | `14_advanced/03_llm_examples/03_6_react_prompting.py` |
| `session_3/3_2_tool_calling.py` | `14_advanced/06_langchain_agents/06_1_tool_calling.py` |
| `session_3/3_3_tool_calling_pydantic.py` | `14_advanced/06_langchain_agents/06_2_tool_calling_pydantic.py` |
| `session_3/3_4_create_database.py` | `14_advanced/10_mcp/10_1_create_database.py` |
| `session_3/3_5_sql_database_toolkit_agent.py` | `14_advanced/06_langchain_agents/06_4_sql_database_toolkit_agent.py` |
| `session_3/3_6_shop_db_agent.py` | `14_advanced/03_llm_examples/03_9_shop_db_agent.py` |
| `session_3/3_7_chaining_tools.py` | `14_advanced/06_langchain_agents/06_5_chaining_tools.py` |
| `session_3/3_8_streaming_steps_ui.py` | `14_advanced/06_langchain_agents/06_9_streaming_steps_ui.py` |
| `session_3/3_9_research_agent_tools.py` | `15_real/research_agent_tools.py` |
| `session_3/3_10_research_agent_tools_serp.py` | `15_real/research_agent_tools_serp.py` |

## Session 4: LangGraph: Stateful Workflows and Routing

`langgraph.json` is the LangGraph Studio config for `4_3_routing_graph.py` (graph `shop_support`; run `langgraph dev` from this folder).

| File | Copied from |
|---|---|
| `session_4/4_1_langgraph_basic.py` | `3_langgraph/3_1_langgraph_basic.py` |
| `session_4/4_2_first_langgraph.py` | `14_advanced/07_langgraph/07_1_first_langgraph.py` |
| `session_4/4_3_routing_graph.py` | `14_advanced/07_langgraph/07_2_routing_graph.py` |
| `session_4/4_4_streaming.py` | `14_advanced/07_langgraph/07_5_streaming.py` |
| `session_4/4_5_order_state_machine.py` | `14_advanced/07_langgraph/07_3_order_state_machine.py` |
| `session_4/langgraph.json` | `14_advanced/07_langgraph/langgraph.json` |
| `session_4/4_6_langgraph_news_summarizer.py` | `3_langgraph/3_2_langgraph_news_summarizer.py` |
| `session_4/4_7_langgraph_news_summarizer_ollama_version.py` | `3_langgraph/3_2_1_langgraph_news_summarizer_ollama_version.py` |
| `session_4/4_8_langgraph_news_summarizer_gemini_version.py` | `3_langgraph/3_2_2_langgraph_news_summarizer_gemini_version.py` |
| `session_4/4_9_langgraph_company_sector_outlook.py` | `3_langgraph/3_2_3_langgraph_company_sector_outlook.py` |
| `session_4/4_10_langgraph_code_review_planner_agent.py` | `3_langgraph/3_3_1_langgraph_code_review_planner_agent.py` |

## Session 5: LangGraph: Cycles, Human-in-the-Loop and Persistence

`5_8_langgraph_guardrails_bank_flask.py` reads the `banking_faqs` collection built by `5_6` and the `guardrail_chromadb` store built by `5_7`; run those first.

| File | Copied from |
|---|---|
| `session_5/5_1_langgraph_looping_agents.py` | `3_langgraph/3_12_langgraph_looping_agents.py.py` |
| `session_5/5_2_human_workflow.py` | `14_advanced/08_langgraph_cycles_HIL_persistence/08_2a_human_workflow.py` |
| `session_5/5_2b_human_llm.py` | `14_advanced/08_langgraph_cycles_HIL_persistence/08_2b_human_llm.py` |
| `session_5/5_3_langgraph_memory.py` | `3_langgraph/3_4_langgraph_memory.py` |
| `session_5/5_4_sqlite_checkpointing_crash_recovery.py` | `14_advanced/08_langgraph_cycles_HIL_persistence/08_3_sqlite_checkpointing_crash_recovery.py` |
| `session_5/5_5_medical_subgraphs.py` | `14_advanced/08_langgraph_cycles_HIL_persistence/08_6_medical_subgraphs.py` |
| `session_5/5_6_langgraph_bank_ntfy_email_flask.py` | `3_langgraph/3_9_langgraph_bank_ntfy_email_flask.py` |
| `session_5/5_7_langgraph_create_guardrails.py` | `3_langgraph/3_10_1_langgraph_create_guardrails.py` |
| `session_5/5_8_langgraph_guardrails_bank_flask.py` | `3_langgraph/3_10_3_langgraph_guardrails_bank_flask.py` |
| `session_5/5_9_langgraph_STM_RAG_chatbot.py` | `3_langgraph/3_11_langgraph_STM_RAG_chatbot.py` |

## Session 6: Multi-Agent Orchestration with CrewAI

`6_2` and `6_4` read `../session_3/shop.db` (run `3_4_create_database.py` first).

| File | Copied from |
|---|---|
| `session_6/6_1_crewai_basics.py` | `14_advanced/13_crew_ai/13_1_crewai_basics.py` |
| `session_6/6_2_crewai_context.py` | `14_advanced/13_crew_ai/13_2_context.py` |
| `session_6/6_2b_crewai_memory.py` | `14_advanced/13_crew_ai/13_2_context_and_memory.py` (an older version; the memory part was removed there, kept here) |
| `session_6/6_3_crew_vs_flow.py` | `14_advanced/13_crew_ai/13_3_crew_vs_flow.py` |
| `session_6/6_4_hierarchical_crew.py` | `14_advanced/13_crew_ai/13_4_hierarchical_crew.py` |
| `session_6/6_5_human_in_the_loop.py` | `14_advanced/13_crew_ai/13_5_human_in_the_loop.py` (since removed there) |
| `session_6/6_6_guardrails_and_reliability.py` | `14_advanced/13_crew_ai/13_8_guardrails_and_reliability.py` (since removed there) |
| `session_6/6_6b_crew_inside_langgraph.py` | `14_advanced/13_crew_ai/13_7_crew_inside_langgraph.py` |
| `session_6/6_7_crewai_observability.py` | `4_crewai/4_5_crewai_observability.py` |

## Session 7: Microsoft Agent Framework and AutoGen

All demos share one story: the SecureBank support desk.

| File | Copied from |
|---|---|
| `session_7/7_1_maf_bank_assistant.py` | new (Microsoft Agent Framework: agent + tools) |
| `session_7/7_2_maf_session_and_structured_output.py` | new (sessions, complaint → SupportTicket) |
| `session_7/7_3_maf_middleware.py` | new (agent and function middleware) |
| `session_7/7_4_maf_tool_approval.py` | new (human approval for transfer_funds) |
| `session_7/7_5_maf_workflow_routing.py` | new (switch-case routing workflow) |
| `session_7/7_6_maf_loan_pipeline_checkpoints.py` | new (fan-out/fan-in + checkpoint resume; writes `loan_checkpoints/`) |
| `session_7/7_7_maf_sequential_concurrent.py` | new (SequentialBuilder, ConcurrentBuilder) |
| `session_7/7_8_maf_handoff_support_desk.py` | new (HandoffBuilder, interactive) |
| `session_7/7_9_maf_observability.py` | new (OpenTelemetry console spans) |
| `session_7/7_10_autogen_bank_assistant.py` | adapted from `5_autogen/5_2_autogen_forex_api.py` (SecureBank twin of 7_1) |
| `session_7/7_11_autogen_round_robin_group_chat.py` | adapted from `5_autogen/5_8_autogen_round_robin_group_chat.py` (loan letter + compliance) |
| `session_7/7_12_autogen_graphflow_loan_checks.py` | adapted from `5_autogen/5_13_autogen_graphflow_parallel_join.py` (twin of 7_6) |
| `session_7/7_13_migrated_round_robin_to_maf.py` | new (7_11 migrated to the Agent Framework) |

## Session 8: Agentic RAG and GraphRAG for Agents

`8_3`–`8_9` share `shop_kb.py`, which loads `help_centre.txt`.

| File | Copied from |
|---|---|
| `session_8/8_1_traditional_vs_agentic_rag.py` | `15_real/traditional_vs_agentic_rag.py` (FAQ index inlined from `15_real/support_ticketing_agent_hitl.py`) |
| `session_8/8_2_loan_eligibility_rag_reasoning.py` | `15_real/loan_eligibility_rag_reasoning.py` |
| `session_8/8_3_self_rag.py` | `14_advanced/14_agentic_rag_graph_rag/14_2_self_rag.py` |
| `session_8/8_4_corrective_rag.py` | `14_advanced/14_agentic_rag_graph_rag/14_3_corrective_rag.py` |
| `session_8/8_4b_hyde_and_multi_query.py` | `14_advanced/14_agentic_rag_graph_rag/14_4_hyde_and_multi_query.py` |
| `session_8/8_5_reranking.py` | `14_advanced/04_rag/04_11_reranking.py` |
| `session_8/8_6_hybrid_search.py` | `14_advanced/04_rag/04_8_hybrid_search.py` |
| `session_8/8_7_graph_rag.py` | `14_advanced/14_agentic_rag_graph_rag/14_5_graph_rag.py` |
| `session_8/8_8_multi_hop_reasoning.py` | `14_advanced/14_agentic_rag_graph_rag/14_6_multi_hop_reasoning.py` |
| `session_8/8_9_ragas_evaluation.py` | `14_advanced/14_agentic_rag_graph_rag/14_1_ragas_evaluation.py` |
| `session_8/shop_kb.py` | `14_advanced/14_agentic_rag_graph_rag/shop_kb.py` |

## Session 9: Deep Agents: Reflection, Planning and Long-Term Memory

`9_2` reads `../session_3/shop.db`. `9_11` writes its notes and report to `deep_research_output/`.

| File | Copied from |
|---|---|
| `session_9/9_1_reflection.py` | `14_advanced/12_deep_agents/12_1_reflection.py` |
| `session_9/9_2_plan_execute_replan.py` | `14_advanced/12_deep_agents/12_2_plan_execute_replan.py` |
| `session_9/9_3_agent_memory_short_term_langgraph.py` | `15_real/agent_memory_short_term_langgraph.py` |
| `session_9/9_4_agent_memory_short_to_external_sqlite_langgraph.py` | `15_real/agent_memory_short_to_external_sqlite_langgraph.py` |
| `session_9/9_5_agent_memory_semantic_langgraph.py` | `15_real/agent_memory_semantic_langgraph.py` |
| `session_9/9_6_agent_memory_procedural_langgraph.py` | `15_real/agent_memory_procedural_langgraph.py` |
| `session_9/9_7_episodic_memory.py` | `14_advanced/12_deep_agents/12_3_episodic_memory.py` |
| `session_9/9_8_memory_consolidation.py` | `14_advanced/12_deep_agents/12_5_memory_consolidation.py` (since removed there) |
| `session_9/9_9_context_management_strategies.py` | `15_real/context_management_strategies.py` |
| `session_9/9_10_learning_from_mistakes.py` | `14_advanced/12_deep_agents/12_4_learning_from_mistakes.py` |
| `session_9/9_11_deep_research_agent.py` | `14_advanced/12_deep_agents/12_5_deep_research_agent.py` |
