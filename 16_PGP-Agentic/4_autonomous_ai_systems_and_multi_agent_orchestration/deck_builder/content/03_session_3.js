const S = "session_3/";

module.exports = {
  section: "Session 3 – LangChain Agents and Tools",
  slides: [
    {
      kind: "opener",
      eyebrow: "Session 3",
      title: "LangChain Agents and Tool Use",
      subtitle: "Prompting techniques that drive agents, custom tools, and agents connected to real systems",
      goals: [
        { icon: "FaPenToSquare", title: "Write prompts that steer agents", text: "personas, few-shot examples, chain-of-thought, ReAct" },
        { icon: "FaScrewdriverWrench", title: "Create and bind custom tools", text: "@tool, bind_tools, and Pydantic schemas" },
        { icon: "FaDatabase", title: "Connect agents to real systems", text: "SQL databases, chained tools and web research" },
      ],
      agenda: [
        "Agent fundamentals (recap)",
        "Prompting techniques that drive agents",
        "Creating custom tools and binding them to an LLM",
        "Tools with Pydantic schemas",
        "SQL database agents",
        "Multi-step reasoning and tool chaining",
        "Tool-augmented research agent",
        "Exercise: the WorldReads Library",
      ],
    },
    {
      title: "Agent Fundamentals: A Quick Recap",
      subtitle: "Unlike a chatbot, an agent makes decisions and performs tasks until the goal is reached",
      demo: "Concept",
      blocks: [
        { type: "flow", loop: "continue until the goal is achieved", items: [
          { icon: "FaEye", label: "Perceive", caption: "Read the environment" },
          { icon: "FaBrain", label: "Reason", caption: "Think about the problem" },
          { icon: "FaSignsPost", label: "Decide", caption: "Choose the next action" },
          { icon: "FaScrewdriverWrench", label: "Act", caption: "Execute it with a tool" },
          { icon: "FaMagnifyingGlassChart", label: "Observe", caption: "Look at the result" },
        ] },
        { type: "callout", eyebrow: "This session", text: "The same loop, built with LangChain: prompts steer the Reason step, tools power the Act step, and a short loop in our own code ties them together." },
      ],
    },

    // ---------------------------------------------------------------- prompting
    {
      title: "System Prompts for Domain-Expert Personas",
      subtitle: "Set the role, expertise, rules and style before any user interaction",
      demo: S + "3_1c_react_prompting.py, 3_6_shop_db_agent.py",
      split: [1, 1.25],
      left: [
        { type: "table", size: 10.5, widths: [1.3, 2.6], head: ["Component", "Purpose"], rows: [
          ["Role", "The assistant's expertise"],
          ["Goal", "The primary objective"],
          ["Knowledge scope", "Domain or information sources"],
          ["Instructions", "How to generate answers"],
          ["Constraints", "What to avoid"],
          ["Output format", "Shape of the response"],
          ["Tone", "Formal, friendly, technical …"],
        ] },
      ],
      right: [
        { type: "code", caption: "Template", code:
`You are an expert <ROLE>.
Your goal is to <OBJECTIVE>.
Use your expertise in <DOMAIN>.
When answering:
- Explain concepts clearly.
- Ask clarifying questions if information is missing.
- Do not make up facts. If uncertain, say so.
Respond in a professional and concise manner.` },
        { type: "code", caption: "Example from the demo (3_1c, the ReAct prompt)", code:
`Answer the question. You can use these actions:
  get_order[order number]  - details of one order
  get_policy[product]      - the return and warranty
                             policy for a product
Use this format, one step at a time ...` },
      ],
    },
    {
      title: "Zero-Shot, One-Shot and Few-Shot Prompting",
      subtitle: "Five customer messages to label – refund, warranty or other – with examples or with none at all",
      demo: S + "3_1_zero_few_shot_and_cot.py",
      split: [1, 1.1],
      left: [
        { type: "text", text: "**The shop's house rule** (never stated in the prompt – only shown in the examples): broken within 7 days → **refund**; broken later → **warranty**, even if they ask for money back." },
        { type: "icons", d: 0.36, size: 10.5, items: [
          { icon: "FaComment", title: "Zero-shot – just ask", text: "Best for QA, summaries, simple classification" },
          { icon: "FaComments", title: "One-shot – one example", text: "Best for teaching a format or style" },
          { icon: "FaLayerGroup", title: "Few-shot – five examples", text: "Best for your own rules, extraction, structured output" },
        ] },
      ],
      right: [
        { type: "table", size: 10.5, widths: [2.6, 1.0], head: ["Prompt (gpt-4o-mini)", "Score"], rows: [
          ["Zero-shot (just ask)", "2/5"],
          ["One-shot (1 example)", "3/5"],
          ["Few-shot (5 examples)", "3/5"],
          ["Few-shot + chain-of-thought", "**5/5**"],
        ] },
        { type: "callout", eyebrow: "Still wrong with plain examples", text: "\"The keyboard broke after 2 months. I want my money back.\" → refund. The words \"money back\" win over the examples." },
      ],
    },
    {
      title: "Chain-of-Thought and Tree-of-Thought Prompting",
      subtitle: "Ask the model to reason step by step, or to compare several lines of reasoning",
      demo: S + "3_1_zero_few_shot_and_cot.py, 3_1b_tree_of_thought.py",
      blocks: [
        { type: "compare", size: 10.5, cols: [
          { title: "CoT: each example shows one line of reasoning", color: "teal", items: [
            "\"The keyboard broke after 2 months. I want my money back.\"",
            "Reasoning: it broke 2 months after delivery, more than 7 days → **warranty**",
            "Score goes from 3/5 to **5/5**",
          ] },
          { title: "ToT: Asha's mouse broke 15 days in; she wants her money back", color: "navy", items: [
            "Full refund → allowed: no, score **0**",
            "Replacement at no cost → allowed: yes, score **8**  ✓ chosen",
            "Troubleshooting first → allowed: yes, score 7",
          ] },
        ] },
        { type: "callout", eyebrow: "Tree-of-thought", text: "One call suggests 3 options; each is then checked on its own against the policy (one line of reasoning, then yes/no and a score). Asking for one score that mixed policy and customer happiness gave the refund 8/10 – splitting the check fixed it." },
      ],
    },
    {
      title: "ReAct Prompting",
      subtitle: "Reason + Act: alternate thinking with tool calls, and use each result to decide the next step\nWe have discussed this in Section 1, earlier; but now want to see the inside working of the loop",
      demo: S + "3_1c_react_prompting.py",
      split: [1, 1.35],
      left: [
        { type: "text", text: "**Question:** Can Asha return order 102 for a refund, or is it a warranty case? (Today is 2026-12-05.)" },
        { type: "chain", items: ["Question", "Thought", "Action", "Observation", "Thought", "Answer"], highlight: [2] },
        { type: "text", size: 10.5, color: "slate", text: "`stop=[\"Observation:\"]` stops the model before it invents a result; our code runs the action and adds the real Observation." },
      ],
      right: [
        { type: "steps", size: 10.5, titleSize: 11.5, gap: 0.09, items: [
          { n: "T", title: "Thought: I need the details of order 102" },
          { n: "A", title: "Action: get_order[102]", color: "navy" },
          { n: "O", title: "Observation: Mouse, Rs 799, delivered 2026-11-20", color: "teal" },
          { n: "A", title: "Action: get_policy[mouse]", color: "navy" },
          { n: "O", title: "Observation: Return within 7 days of delivery. Warranty 6 months.", color: "teal" },
          { n: "✓", title: "Answer: no refund – beyond the 7-day window; she can use the 6-month warranty", color: "slate" },
        ] },
      ],
    },

    // ---------------------------------------------------------------- tools
    {
      title: "Tool Calling: The LLM Asks, the App Acts",
      subtitle: "On its own, an LLM cannot query an API, send an email, read a database or run a function",
      demo: S + "3_2_tool_calling.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaUser", label: "User", caption: "\"Where is order 103?\"" },
          { icon: "FaBrain", label: "LLM decides", caption: "\"I need to look it up\"" },
          { icon: "FaFileCode", label: "Tool call", caption: "get_order(order_id=103)" },
          { icon: "FaGears", label: "App executes", caption: "Our code runs the function" },
          { icon: "FaReply", label: "Answer", caption: "LLM reads the result and replies" },
        ] },
        { type: "callout", eyebrow: "Key point", text: "The LLM never executes anything. It only generates a structured request; the application decides whether and how to run it. \"Hello!\" needs no tool – the model just answers." },
      ],
    },
    {
      title: "Tools in LangChain",
      subtitle: "Define with @tool, attach with bind_tools, and constrain inputs with Pydantic",
      demo: S + "3_2_tool_calling.py, 3_3_tool_calling_pydantic.py",
      left: [
        { type: "code", caption: "Define a tool and bind it to the LLM", code:
`@tool
def get_order(order_id: int) -> str:
    """Look up one order by its number: product,
    amount, status and order date."""
    ...   # a SELECT on shop.db

warranty_tool = StructuredTool.from_function(
    func=warranty_months,
    name="get_warranty_months",
    description="How many months of warranty "
                "a product has.")

llm_with_tools = llm.bind_tools(
    [get_order, warranty_tool])` },
      ],
      right: [
        { type: "code", caption: "Pydantic in, Pydantic out (3_3)", code:
`class OrderInput(BaseModel):
    order_id: int = Field(ge=100, le=999)

@tool("get_order", args_schema=OrderInput)
def get_order(order_id: int) -> str: ...
# order 7 -> "Input should be greater than
#             or equal to 100"

class OrderReply(BaseModel):
    order_id: int; product: str; amount: int
    status: str; reply_to_customer: str

answer = llm.with_structured_output(
    OrderReply).invoke(messages)
# order_id=103 product='Mobile' amount=24999 ...` },
        { type: "text", size: 11, color: "slate", text: "Pydantic makes sure what goes to and from the LLM matches a schema – wrong types fail fast." },
      ],
    },
    {
      title: "Talking to Databases: SQLDatabaseToolkit",
      subtitle: "Natural language → SQL query → answer",
      demo: S + "3_4_create_database.py → 3_5_sql_database_toolkit_agent.py, 3_6_shop_db_agent.py",
      blocks: [
        { type: "text", text: "\"Which customer has spent the most in total, and on which products?\" – the agent lists the tables, reads the schema, checks and runs its SQL: **Asha Rao, Rs 65,799 – Laptop and Mouse**. `3_6` does the same with a hand-written `run_sql` tool on the OpenAI Agents SDK." },
        { type: "tiles", cols: 2, items: [
          { icon: "FaTableList", title: "sql_db_list_tables", text: "Which tables exist?" },
          { icon: "FaSitemap", title: "sql_db_schema", text: "Columns of the chosen tables" },
          { icon: "FaPlay", title: "sql_db_query", text: "Run a SQL query" },
          { icon: "FaCircleCheck", title: "sql_db_query_checker", text: "Check a query before running it" },
        ] },
        { type: "callout", eyebrow: "Production tip", text: "Open the database read-only – an LLM that can write SQL can also write DELETE. `3_6` connects with `mode=ro`; a docstring alone doesn't stop a DELETE." },
      ],
    },
    {
      title: "The Agent Loop, in Our Own Code",
      subtitle: "The bind_tools idea from 3_2, repeated until the LLM stops asking for tools",
      demo: S + "3_5_sql_database_toolkit_agent.py, 3_7_chaining_tools.py",
      split: [1.35, 1],
      left: [
        { type: "code", caption: "run_agent() from 3_5 (prints and try/except left out)", code:
`def run_agent(question, max_steps=8):
    messages = [SystemMessage(SYSTEM_PROMPT),
                HumanMessage(question)]

    for _ in range(max_steps):
        ai_message = llm_with_tools.invoke(messages)
        messages.append(ai_message)

        if not ai_message.tool_calls:
            return ai_message.content

        for tool_call in ai_message.tool_calls:
            tool = tools_by_name[tool_call["name"]]
            result = tool.invoke(tool_call["args"])
            messages.append(ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]))` },
      ],
      right: [
        { type: "steps", size: 10.5, titleSize: 11.5, items: [
          { title: "Ask the LLM", text: "It sees the question and all results so far" },
          { title: "No tool calls?", text: "Then this is the final answer, so stop" },
          { title: "Run the tools", text: "Our code runs them, not the LLM" },
          { title: "Feed the results back", text: "Each ToolMessage goes into the history; loop again" },
          { title: "Limit the steps", text: "max_steps stops a confused agent from looping forever" },
        ] },
      ],
    },
    {
      title: "Multi-Step Reasoning: Chaining Tools",
      subtitle: "\"Is Asha Rao's mouse still under warranty?\" – no single tool can answer that",
      demo: S + "3_7_chaining_tools.py, 3_8_streaming_steps_ui.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaUser", label: "Question", caption: "Customer name" },
          { icon: "FaListUl", label: "get_customer_orders()", caption: "→ 102, Mouse, 2026-11-20" },
          { icon: "FaShieldHalved", label: "get_warranty_months()", caption: "Mouse → 6" },
          { icon: "FaCalendarDays", label: "warranty_end_date()", caption: "→ 2027-05-20" },
          { icon: "FaReply", label: "Answer", caption: "Still under warranty" },
        ] },
        { type: "callout", eyebrow: "Two details", text: "`parallel_tool_calls=False` makes the model call one tool at a time, so it never guesses the product before it knows it. `3_8` runs the same tools with `create_react_agent` and streams each step into a Streamlit page." },
      ],
    },
    {
      title: "Tool-Augmented Research Agent",
      subtitle: "Search the web, dig deeper where needed, and save a report of what it found",
      demo: S + "3_9_research_agent_tools.py, 3_10_research_agent_tools_serp.py",
      blocks: [
        { type: "flow", items: [
          { icon: "FaCalendarDays", label: "get_current_date()", caption: "When the topic depends on recency" },
          { icon: "FaMagnifyingGlass", label: "web_search()", caption: "Tavily (3_9) or SerpAPI (3_10)" },
          { icon: "FaCode", label: "fetch_page_content()", caption: "BeautifulSoup reads promising pages" },
          { icon: "FaFileLines", label: "save_report()", caption: "Markdown file with sources" },
        ] },
        { type: "callout", eyebrow: "Different framework", text: "These two demos use the OpenAI Agents SDK from Session 1, not LangChain. The agent decides the tool order, and the script then checks that the report file really exists." },
      ],
    },
    {
      title: "Exercise: Library Tools and an Agent Loop",
      subtitle: "Practise this session on WorldReads Library – the problems and a starter file, no solution",
      demo: S + "3_11_exercise_library.py   (exercise – no solution given)",
      split: [1.15, 1],
      left: [
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "A house rule", text: "Waiver labels: zero-shot vs few-shot on 5 messages" },
          { title: "Three tools", text: "find_book, member_loans, fine_for (Pydantic input)" },
          { title: "An agent loop", text: "Max 6 steps; print every tool call" },
          { title: "The SQL toolkit", text: "Which books are out, and who has them? (read-only)" },
        ] },
      ],
      right: [
        { type: "code", caption: "To get started", size: 10, code: "cd code/library_case\npython create_library_db.py   # once\n\n\"How much does Emma Clarke owe?\"\n  member_loans -> fine_for\n  expected: $5.50\n\nWaivers above $10 -> chief librarian" },
        { type: "text", size: 10.5, color: "slate", text: "Members, rules and today's date: `code/library_case/README.md`." },
      ],
    },
    {
      kind: "summary",
      title: "Session 3 Summary",
      subtitle: "What you built today",
      built: [
        { tag: "3_1", title: "Prompting techniques", text: "Few-shot (2/5 → 5/5 with CoT), tree-of-thought and ReAct" },
        { tag: "3_2", title: "Custom tools", text: "@tool, bind_tools and Pydantic input schemas" },
        { tag: "3_5", title: "SQL agent", text: "Questions about the shop database, with our own agent loop" },
        { tag: "3_7", title: "Tool chaining", text: "One tool's output becomes the next tool's input" },
        { tag: "3_9", title: "Research agent", text: "Search, scrape and summarise" },
      ],
      takeaways: [
        "Prompts are the agent's operating manual – structure them",
        "The LLM requests tool calls; your code runs them",
        "A clear docstring and schema are what make a tool usable",
        "Chain tools when one output is the next one's input",
        "Restrict what tools can do (read-only DB, allow-lists)",
      ],
      next: "Session 4: LangGraph – Stateful Workflows and Routing",
    },
  ],
};
