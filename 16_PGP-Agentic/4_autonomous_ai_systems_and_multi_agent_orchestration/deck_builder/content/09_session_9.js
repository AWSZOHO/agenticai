const S = "session_9/";

module.exports = {
  section: "Session 9 – Deep Agents",
  slides: [
    {
      kind: "opener",
      eyebrow: "Session 9",
      title: "Deep Agents: Reflection, Planning and Memory",
      subtitle: "Agents that check their own work, plan and re-plan, remember, and get better from their mistakes",
      goals: [
        { icon: "FaMagnifyingGlassChart", title: "Add self-reflection", text: "generate, critique and revise until a quality bar is met" },
        { icon: "FaListOl", title: "Plan, execute and re-plan", text: "plans that change when new facts arrive" },
        { icon: "FaMemory", title: "Give agents long-term memory", text: "episodic, semantic and procedural – plus consolidation" },
        { icon: "FaBrain", title: "Combine it all", text: "context management, self-improvement, one unified architecture" },
      ],
      agenda: [
        "What makes an agent \"deep\"",
        "Self-reflection with a quality threshold",
        "Plan-and-Execute",
        "Replanning",
        "Long-term memory types",
        "Episodic memory",
        "Memory consolidation",
        "Context propagation and trimming",
        "Self-improvement from failures",
        "A deep research agent",
        "Unified architecture: reflection + planning + memory",
        "Exercise: the WorldReads Library",
      ],
    },
    {
      title: "What Makes an Agent \"Deep\"",
      subtitle: "It doesn't just produce an answer – it evaluates its own process and adapts",
      demo: "Concept",
      blocks: [
        { type: "text", text: "**Basic agent**", size: 12 },
        { type: "chain", gapBefore: 0.08, items: ["User", "LLM", "Tool", "Answer"] },
        { type: "text", text: "**Deeper agent**", size: 12 },
        { type: "chain", gapBefore: 0.08, items: ["User", "Think about the task", "Plan", "Act", "Observe", "Evaluate", "Revise strategy", "Answer"], highlight: [5, 6] },
        { type: "compare", size: 11.5, cols: [
          { title: "Normal reasoning", color: "slate", items: ["\"How do I solve this?\""] },
          { title: "Meta-cognition", color: "teal", items: ["\"Is my way of solving this working?\""] },
        ] },
      ],
    },
    {
      title: "Self-Reflection: Generate → Verify → Revise",
      subtitle: "Asha's mouse reply: a writer drafts, a stricter critic scores it against a checklist",
      demo: S + "9_1_reflection.py",
      split: [1, 1.15],
      left: [
        { type: "chain", items: ["draft", "critic: score < 9", "rewrite", "critic: score ≥ 9", "STOP"], highlight: [4] },
        { type: "tiles", cols: 1, size: 10, titleSize: 11, items: [
          { icon: "FaListCheck", title: "Checklist critic", text: "gpt-4o checks the facts: delivery date, 7-day returns, 6-month warranty" },
          { icon: "FaStop", title: "Stopping rule", text: "Score 9/10 or 3 rounds, whichever comes first" },
        ] },
      ],
      right: [
        { type: "code", caption: "What the run printed", size: 9.5, code: `DRAFT 1: "...within the 7-day return period..."
CRITIC: 3/10 - wrong, delivered 20 Nov,
        the return period has passed

DRAFT 2: return period passed; the 6-month
  warranty covers it - send a photo and we
  replace it in 3 working days
CRITIC: 9/10 -> stop` },
      ],
    },
    {
      title: "Plan-and-Execute, Revisited",
      subtitle: "Planning decides what to do (strategy); execution does it (action)",
      demo: S + "9_2_plan_execute_replan.py",
      split: [1.2, 1],
      left: [
        { type: "text", text: "**Asha asks for a refund on her mouse (order 102).**", size: 11.5 },
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Plan", text: "1 look up order · 2 check policy · 3 refund if allowed · 4 email" },
          { title: "Do step 1", text: "look_up_orders → Mouse, delivered 2026-11-20" },
          { title: "Do step 2", text: "read_policy → returns only within 7 days" },
          { title: "Re-plan", text: "Drop the refund; email that a refund is not possible" },
        ] },
      ],
      right: [
        { type: "icons", d: 0.42, items: [
          { icon: "FaListOl", title: "Planner", text: "Writes the numbered plan" },
          { icon: "FaPersonRunning", title: "Executor", text: "Calls tools: shop.db, the FAQ, send_email" },
          { icon: "FaRoute", title: "Replanner", text: "Re-examines the plan after every step" },
        ] },
      ],
    },
    {
      title: "Replanning",
      subtitle: "Update the plan when new information arrives – during execution the agent may discover that…",
      demo: S + "9_2_plan_execute_replan.py",
      blocks: [
        { type: "tiles", cols: 4, size: 10.5, items: [
          { icon: "FaBan", title: "A resource is unavailable" },
          { icon: "FaPlugCircleXmark", title: "A tool fails" },
          { icon: "FaTriangleExclamation", title: "Facts contradict an assumption" },
          { icon: "FaBolt", title: "New information changes things" },
          { icon: "FaCircleCheck", title: "A task is already done" },
          { icon: "FaLinkSlash", title: "A dependency is missing" },
          { icon: "FaHourglassHalf", title: "The approach is too slow or costly" },
          { icon: "FaComputerMouse", title: "In the demo", text: "The return policy drops the refund step" },
        ] },
      ],
    },

    // ---------------------------------------------------------------- memory
    {
      title: "Memory Types",
      subtitle: "Keep context, remember preferences, recall past work – and stop asking the same questions",
      demo: S + "9_3_agent_memory_short_term_langgraph.py → 9_4",
      blocks: [
        { type: "table", size: 10.5, widths: [1.9, 2.2, 1.4, 2.5], head: ["Memory type", "Purpose", "Lifetime", "Example"], rows: [
          ["Short-term (working)", "The current conversation", "Minutes / session", "Previous chat messages"],
          ["Long-term", "Persistent user knowledge", "Days to years", "Preferences, profile"],
          ["External", "Stored outside the agent", "Persistent", "ChromaDB, SQL, Redis"],
          ["Semantic", "Facts and knowledge", "Persistent", "\"Python is your preferred language\""],
          ["Episodic", "Past interactions", "Persistent", "Earlier support sessions"],
          ["Procedural", "Learned procedures", "Persistent", "How to deploy an application"],
        ] },
      ],
    },
    {
      title: "Memory Demos, in Order",
      subtitle: "Each script adds one memory capability",
      demo: S + "9_3 → 9_7",
      blocks: [
        { type: "steps", items: [
          { title: "Short-term memory", text: "`9_3_agent_memory_short_term_langgraph.py` – recall within one thread only" },
          { title: "Short-term → long-term", text: "`9_4_…_short_to_external_sqlite_langgraph.py` – facts worth keeping are promoted into SQLite" },
          { title: "The three long-term types", text: "`9_5_…_semantic`, `9_6_…_procedural` and `9_7_episodic_memory.py`" },
        ] },
      ],
    },
    {
      title: "Long-Term Memory: Three Kinds",
      subtitle: "Episodic = experiences.  Semantic = knowledge.  Procedural = skills.",
      demo: S + "9_5_agent_memory_semantic_langgraph.py, 9_6_agent_memory_procedural_langgraph.py",
      blocks: [
        { type: "cards", size: 11, items: [
          { icon: "FaClockRotateLeft", title: "Episodic", tag: "What happened?", lines: ["\"We discussed Project X last Tuesday.\""] },
          { icon: "FaBook", title: "Semantic", tag: "What do I know?", lines: ["\"Project X uses PostgreSQL.\""] },
          { icon: "FaGears", title: "Procedural", tag: "How do I do it?", lines: ["\"Deploy Project X using this procedure.\""] },
        ] },
      ],
    },
    {
      title: "Episodic Memory in Practice",
      subtitle: "Store specific past episodes outside the model and recall them when a similar case arrives",
      demo: S + "9_7_episodic_memory.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaDatabase", label: "Seed", caption: "10 past shop tickets in ChromaDB" },
          { icon: "FaMagnifyingGlass", label: "recall()", caption: "Find the 2 most similar episodes" },
          { icon: "FaFileLines", label: "Prompt", caption: "\"Use these similar PAST resolved cases\"" },
          { icon: "FaReply", label: "Answer", caption: "Grounded in past resolutions" },
          { icon: "FaFloppyDisk", label: "remember()", caption: "Store this case: memory 10 → 11", color: "coral" },
        ] },
        { type: "code", caption: "Asha's message recalls", code: `"Scroll wheel stopped after 2 months -> warranty: photo, then a replacement"
The next customer with a broken mouse recalls Asha's case.` },
      ],
    },
    {
      title: "Memory Consolidation",
      subtitle: "Summarise and compress old episodes before they pile up",
      demo: S + "9_8_memory_consolidation.py",
      blocks: [
        { type: "compare", size: 11, cols: [
          { title: "Without consolidation", color: "slate", items: ["Day 1 → episode 1 … day 100 → episode 100", "Large, redundant, expensive to search", "Hard to reason over"] },
          { title: "With consolidation", color: "teal", items: ["Find common patterns across episodes", "Replace each group with one dense summary", "Swap the summaries into the vector store"] },
        ] },
        { type: "chain", items: ["8 episodes", "3 patterns: 2FA issue · card declined · subscription cancellation", "3 summaries"], highlight: [2] },
      ],
    },
    {
      title: "Context Propagation and Trimming",
      subtitle: "Pass the right information forward – and keep it within the context window",
      demo: S + "9_9_context_management_strategies.py",
      split: [1, 1.25],
      left: [
        { type: "text", text: "**The same 16-message support chat, trimmed five ways:**", size: 11.5 },
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Message 0 states order #ORD-88213" },
          { title: "15 later messages bury it" },
          { title: "The follow-up asks for that order number" },
          { title: "Sliding window is expected to lose it" },
        ] },
      ],
      right: [
        { type: "table", size: 10, widths: [1.6, 2.6, 1.4], head: ["Trimming strategy", "How", "Best for"], rows: [
          ["Sliding window", "Keep only the latest N messages", "Chatbots"],
          ["Summarisation", "Replace older turns with a summary", "Long conversations"],
          ["Semantic retrieval", "Pull back only relevant memories", "Long-term memory"],
          ["Token-based", "Drop the oldest content at a token limit", "Production"],
          ["Priority-based", "Always keep critical facts, drop details", "Enterprise agents"],
        ] },
      ],
    },
    {
      title: "Self-Improvement from Failures",
      subtitle: "Learn corrected facts from mistakes – good answers leave no trace, mistakes leave a lesson",
      demo: S + "9_10_learning_from_mistakes.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaMagnifyingGlass", label: "recall_lessons", caption: "Any past lessons relevant to this query?" },
          { icon: "FaReply", label: "respond", caption: "Answer, guided by recalled lessons" },
          { icon: "FaGavel", label: "evaluate", caption: "An LLM judge with the FAQ grades the answer", color: "coral" },
          { icon: "FaFloppyDisk", label: "maybe_store_lesson", caption: "Only if score < 7: store the corrected fact, not the bad answer", color: "teal" },
        ] },
        { type: "compare", size: 10.5, cols: [
          { title: "Q1: How long is the mouse warranty?", color: "slate", items: ["Answer \"one year\" → 0/10", "LESSON stored: 6 months from delivery"] },
          { title: "Q2: My mouse is 8 months old", color: "teal", items: ["Lesson recalled", "\"No longer covered\" → 7/10"] },
        ] },
      ],
    },
    {
      title: "A Deep Research Agent, Built by Hand",
      subtitle: "To-dos, files and sub-agents let one agent work through a long task",
      demo: S + "9_11_deep_research_agent.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaListCheck", label: "write_todos", caption: "Break the question into research steps" },
          { icon: "FaUsers", label: "Sub-agents", caption: "Each researches one step" },
          { icon: "FaFloppyDisk", label: "write_file", caption: "notes/1.md, 2.md, 3.md" },
          { icon: "FaFileLines", label: "report.md", caption: "read_file the notes, write the report", color: "teal" },
        ] },
        { type: "callout", eyebrow: "The run", text: "\"Which budget wireless mice should our shop stock?\" → report.md recommends Logitech M185, TECKNET and Redragon M612." },
      ],
    },
    {
      title: "One Unified Deep-Agent Architecture",
      subtitle: "Memory informs planning → planning guides execution → reflection evaluates it → replanning adapts",
      demo: "Concept",
      blocks: [
        { type: "flow", loop: "the cycle repeats as the agent works", items: [
          { icon: "FaMemory", label: "Memory", caption: "What do I know?" },
          { icon: "FaListOl", label: "Planning", caption: "What should I do?" },
          { icon: "FaPersonRunning", label: "Execution", caption: "How do I act?" },
          { icon: "FaMagnifyingGlassChart", label: "Reflection", caption: "Is it working?", color: "coral" },
          { icon: "FaRoute", label: "Replanning", caption: "What should change?", color: "teal" },
        ] },
        { type: "callout", eyebrow: "Your exercise", text: "Each stage has its own demo today: reflection (9_1), planning and replanning (9_2), memory (9_3–9_10), long tasks (9_11). Putting all five together is your exercise." },
      ],
    },
    {
      title: "Exercise: A Library Assistant That Improves Itself",
      subtitle: "Practise this session on WorldReads Library – the problems and a starter file, no solution",
      demo: S + "9_12_exercise_library.py   (exercise – no solution given)",
      split: [1.15, 1],
      left: [
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Reflection", text: "Emma's overdue reminder vs a 5-point checklist" },
          { title: "Plan, do, re-plan", text: "Sapiens has no copies: offer a reservation" },
          { title: "Episodic memory", text: "Recall the 2 most similar past waiver cases" },
          { title: "Learning from mistakes", text: "A judge with the rules stores a lesson" },
        ] },
      ],
      right: [
        { type: "code", caption: "To get started", size: 10, code: "cd code/library_case\npython create_library_db.py   # once\n\n\"My grandmother was ill, can my\n $7 fine be waived?\"\n  -> recalls: hospital, $4, waived\n  -> $7 is under $10: the branch\n     librarian can waive it" },
        { type: "text", size: 10.5, color: "slate", text: "Members, rules and today's date: `code/library_case/README.md`." },
      ],
    },
    {
      kind: "summary",
      title: "Session 9 and Course Summary",
      subtitle: "What you built today – and across the course",
      built: [
        { tag: "9_1", title: "Reflection loops", text: "Generate, critique and revise to a quality bar" },
        { tag: "9_2", title: "Replanning", text: "A refund plan that changes when the policy says no" },
        { tag: "9_7", title: "Episodic memory", text: "Past shop tickets recalled and consolidated" },
        { tag: "9_10", title: "Learning from mistakes", text: "Lessons stored only when the agent was wrong" },
        { tag: "9_11", title: "Deep research agent", text: "To-dos, files and sub-agents" },
        { tag: "S1–9", title: "The full journey", text: "SDK agents → LangChain → LangGraph → crews and teams → agentic RAG → deep agents" },
      ],
      takeaways: [
        "Deep agents evaluate how they are doing, not just what to do",
        "Reflection needs a rubric and a stopping rule",
        "Plan up front for long tasks; replan when facts change",
        "Choose the memory type by what must be remembered",
        "Trim context deliberately – the window is a budget",
      ],
      next: "Thank you! Keep building – the code is at github.com/atulkahatecdac/agenticai",
    },
  ],
};
