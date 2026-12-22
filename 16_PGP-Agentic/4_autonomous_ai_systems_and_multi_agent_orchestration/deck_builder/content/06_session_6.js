const S = "session_6/";

module.exports = {
  section: "Session 6 – CrewAI",
  slides: [
    {
      kind: "opener",
      eyebrow: "Session 6",
      title: "Multi-Agent Orchestration with CrewAI",
      subtitle: "Teams of role-playing agents (crews) and the event-driven flows that control them",
      goals: [
        { icon: "FaPeopleGroup", title: "Build crews from agents and tasks", text: "roles, goals, tools, context and memory" },
        { icon: "FaDiagramProject", title: "Control execution with Flows", text: "@start, @listen, @router and shared state" },
        { icon: "FaUserTie", title: "Delegate with managers and humans", text: "hierarchical crews, levels of autonomy" },
        { icon: "FaShieldHalved", title: "Make crews reliable and observable", text: "guardrails, error handling, LangSmith" },
      ],
      agenda: [
        "CrewAI concepts: agents, tasks, crews",
        "Context and memory",
        "Crew vs Flow, and conditional routing",
        "Hierarchical crews and manager agents",
        "Human-in-the-loop and controlled autonomy",
        "Guardrails, error handling and reliability",
        "Observability with LangSmith",
        "Exercise: the WorldReads Library",
      ],
    },
    {
      title: "What Is CrewAI?",
      subtitle: "A Python framework where AI agents with different roles collaborate on complex tasks",
      demo: S + "6_1_crewai_basics.py",
      blocks: [
        { type: "cards", size: 10.5, items: [
          { icon: "FaUser", title: "Agents", tag: "Team members", lines: ["**Role:** what they do", "**Goal:** what they aim for", "**Backstory:** context that sharpens them", "**Tools:** what they can call"] },
          { icon: "FaListCheck", title: "Tasks", tag: "Assignments", lines: ["**Description:** what to do", "**Expected output:** format and content", "**Agent:** who does it", "e.g. \"Customer message: {message} – write a reply\""] },
          { icon: "FaUserTie", title: "Crew", tag: "Team lead", lines: ["Delegates tasks", "Coordinates the agents", "Runs the process", "Combines the results"] },
          { icon: "FaScrewdriverWrench", title: "Tools", tag: "Utilities", lines: ["File readers, web search, APIs, databases", "Custom tools for your domain"] },
        ] },
      ],
    },
    {
      title: "Context and Memory",
      subtitle: "Context passes work forward inside one run; memory carries facts from one run to the next",
      demo: S + "6_2_crewai_context.py, 6_2b_crewai_memory.py",
      split: [1, 1],
      left: [
        { type: "flow", items: [
          { icon: "FaMagnifyingGlass", label: "Order Clerk", caption: "looks up Asha's orders in shop.db" },
          { icon: "FaPen", label: "Reply Writer", caption: "gets the clerk's result" },
        ] },
        { type: "code", caption: "Context – inside one run (6_2)", code:
`reply_task = Task(
    description="{customer} asks: {message}",
    agent=writer,
    context=[lookup_task],
)
# "Your mouse was delivered on November 20,
#  2026, and it cost Rs. 799."` },
      ],
      right: [
        { type: "flow", items: [
          { icon: "FaApple", label: "Run 1: AAPL", caption: "saves margin 27.6%, growth 11.7%" },
          { icon: "FaDatabase", label: "Memory", caption: "short-term, long-term, entity", color: "coral" },
          { icon: "FaWindows", label: "Run 2: MSFT", caption: "recalls Apple's figures" },
        ] },
        { type: "code", caption: "Memory – across runs (6_2b)", code:
`crew = Crew(..., memory=True,
            entity_memory=RecallEntityMemory())
crew.kickoff(inputs={"ticker": "AAPL", ...})
crew.kickoff(inputs={"ticker": "MSFT", ...})` },
        { type: "callout", size: 11, eyebrow: "Why RecallEntityMemory", text: "CrewAI drops matches below 0.6; Apple's facts scored ~0.5, so 6_2b uses 0.45." },
      ],
    },
    // ---------------------------------------------------------------- flows
    {
      title: "Crew vs Flow",
      subtitle: "Crew = who does the work.  Flow = Manager who decides how the application runs.",
      demo: S + "6_3_crew_vs_flow.py",
      blocks: [
        { type: "compare", size: 11.5, cols: [
          { title: "Crew", color: "navy", items: ["A team of agents working together", "Focus: collaboration", "Agents perform the tasks", "Good for multi-agent work"] },
          { title: "Flow", color: "teal", items: ["Controls the overall application", "Focus: orchestration", "Decides what happens next", "Good for complex, branching workflows"] },
        ] },
        { type: "chain", items: ["START", "Sort the message", "Route on its kind", "Support → Crew writes the reply", "Other → a polite no, no crew"], highlight: [2] },
      ],
    },
    {
      title: "Flow Building Blocks",
      subtitle: "Three decorators",
      blocks: [
        { type: "tiles", cols: 3, items: [
          { icon: "FaPlay", title: "@start", text: "Where the flow begins (there can be several)" },
          { icon: "FaEarListen", title: "@listen", text: "Run when another step's output arrives" },
          { icon: "FaCodeBranch", title: "@router", text: "Choose which path to take" },
        ] },
        { type: "cols", ratio: [1, 1], cols: [
          [{ type: "code", size: 7.8, code:
`class BlogFlow(Flow):
    @start()
    def pick_topic(self):
        self.state["topic"] = "AI agents"

    @listen(pick_topic)
    def write_draft(self):
        # hand off to a Crew of writer agents
        return WriterCrew().crew().kickoff(
            inputs={"topic": self.state["topic"]})

    @router(write_draft)
    def check_quality(self, draft):
        return "publish" if len(str(draft)) > 500 else "rewrite"` }],
          [{ type: "code", size: 7.8, code:
`    @listen("publish")
    def publish(self):
        print("Published!")

    @listen("rewrite")
    def rewrite(self):
        return WriterCrew().crew().kickoff(
            inputs={"topic": self.state["topic"],
                    "note": "Make it longer and deeper"})` }],
        ] },
        { type: "callout", text: "**Problem:** rewrite would run once and stop. How to make rewrite go back through the quality check?" },
      ],
    },
    {
      title: "Flow Looping",
      subtitle: "Using **or_**",
      blocks: [
        { type: "callout", text: "By default, the rewrite function would execute only once – to make it run till we get a satisfactory result, we need to make it loop. Now the quality check router listens to both write and rewrite." },
        { type: "code", code:
`from crewai.flow.flow import or_

@router(or_(write_draft, rewrite))
def check_quality(self, draft):
    return "publish" if len(str(draft)) > 500 else "rewrite"` },
        { type: "callout", text: "**Note:** This may result into an endless loop. Add a retry counter in self.state so that it cannot loop forever if the rewrite is never satisfactory." },
      ],
    },
    {
      title: "Building a Flow: Call the Crew Only When Needed",
      subtitle: "Sort each message; support questions go to a crew, anything else gets a polite no",
      demo: S + "6_3_crew_vs_flow.py",
      split: [1.25, 1],
      left: [
        { type: "code", caption: "6_3_crew_vs_flow.py (condensed)", code:
`class SupportState(BaseModel):
    message: str = ""
    kind: str = ""
    reply: str = ""

class SupportFlow(Flow[SupportState]):
    @start()
    def sort_message(self): ...     # LLM: yes/no
    @router(sort_message)
    def choose_path(self):
        return self.state.kind      # support | other
    @listen("support")
    def answer_with_crew(self): ... # Crew.kickoff()
    @listen("other")
    def say_no(self): ...
    @listen(or_(answer_with_crew, say_no))
    def finish(self): ...` },
      ],
      right: [
        { type: "code", size: 8.5, caption: "Our run", code:
`"How long is the warranty on a keyboard?"
  [sort_message] support
  [finish] The warranty on a keyboard is
    1 year from the date of delivery. ...
    The Shop Team

"Write me a poem about the sea."
  [sort_message] other
  [finish] Sorry, we can only help with
    questions about your orders and our
    products.` },
        { type: "callout", size: 11, eyebrow: "Why a flow", text: "The second message never reaches the crew: no agent runs, no time or money spent." },
      ],
    },

    // ---------------------------------------------------------------- control
    {
      title: "Crew Process: Sequential or Hierarchical",
      subtitle: "How the agents inside one crew share the work – Process is inside a crew, Flow is around crews",
      blocks: [
        { type: "compare", size: 10.5, codeSize: 8.5, cols: [
          { title: "Sequential – an assembly line", color: "navy", items: [
            "Tasks run in order, each output feeding the next; you assign every agent. The default.",
          ], code:
`crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
)` },
          { title: "Hierarchical – a team with a boss", color: "teal", items: [
            "A manager agent delegates, reviews and can send work back. Needs `manager_llm` or `manager_agent`.",
          ], code:
`crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, write_task],
    process=Process.hierarchical,
    manager_llm="gpt-4o",  # or manager_agent=...
)` },
        ] },
        { type: "cols", ratio: [1.25, 1], cols: [
          [{ type: "callout", eyebrow: "Which to pick?", text: "**Sequential:** known steps – cheaper, faster, easier to debug. **Hierarchical:** open-ended work – more calls, less predictable." }],
          [{ type: "callout", eyebrow: "\"Hybrid\"", text: "Not a setting – a Flow runs a sequential crew in one step, a hierarchical one in another." }],
        ] },
      ],
    },
    {
      title: "Hierarchical Crews and Manager Agents",
      subtitle: "Asha wants her money back for the mouse – a manager (gpt-4o) decides whom to ask, checks the answers, and decides",
      demo: S + "6_4_hierarchical_crew.py",
      blocks: [
        { type: "cols", ratio: [1.1, 1], cols: [
          [{ type: "tree", boxW: 1.6, rows: [[{ label: "Support Manager", fill: "coral" }], ["Order Clerk", "Policy Expert", "Reply Writer"], [{ label: "Decision for Asha", fill: "navy" }]] }],
          [{ type: "bullets", size: 11.5, items: ["Understands the overall objective", "Delegates work to specialists", "Reviews their results and decides", "Use it only when needed: a sequential crew is simpler and cheaper"] }],
        ] },
        { type: "callout", eyebrow: "Our run", text: "Manager → Policy Expert, → Order Clerk, → Reply Writer. Decision: **replacement under the 6-month warranty; no refund – the return period is over**. We never said whom to ask or in which order." },
      ],
    },
    {
      title: "Human-in-the-Loop and Controlled Autonomy",
      subtitle: "Decide how much the crew may do on its own",
      demo: S + "6_5_human_in_the_loop.py",
      split: [1.35, 1],
      left: [
        { type: "table", size: 10.5, widths: [1.7, 1.6, 1.8], head: ["Level", "Agent behaviour", "Example"], rows: [
          ["Human-in-the-loop", "A human approves each action", "Approve a trade recommendation (this demo)"],
          ["Human-on-the-loop", "A human supervises", "A review dashboard"],
          ["Human-out-of-the-loop", "Fully autonomous", "The snapshot summary in 6_2b"],
        ] },
      ],
      right: [
        { type: "tree", boxW: 1.6, rows: [["Agent"], ["Recommendation"], [{ label: "Human review", fill: "coral" }], [{ label: "Approve → Execute", fill: "teal" }, "Reject → Revise"]] },
      ],
    },
    {
      title: "Guardrails, Error Handling and Reliability",
      subtitle: "Agents fail – plan for it",
      demo: S + "6_6_guardrails_and_reliability.py, 6_6b_crew_inside_langgraph.py",
      blocks: [
        { type: "cols", cols: [
          [
            { type: "text", text: "**Why agents fail**", size: 12.5 },
            { type: "bullets", size: 11, items: ["Hallucinate", "Return incomplete information", "Call the wrong tool", "Produce invalid output", "Get stuck in a loop", "Depend on a service that is down"] },
          ],
          [
            { type: "text", text: "**What a guardrail checks**", size: 12.5 },
            { type: "bullets", size: 11, items: ["**In the demo:** states buy, hold or sell", "**In the demo:** gives reasoning, not one word", "**In the demo:** any claimed price is near the real one", "Also common: required fields, evidence, confidence", "Also common: read-only SQL, allowed value ranges"] },
          ],
        ] },
        { type: "chain", items: ["Format", "Content", "Quality", "Safety / policy"], highlight: [0, 1, 2, 3] },
        { type: "callout", eyebrow: "6_6b: a crew inside a LangGraph node", text: "Plain code checks the shop's house rules (under 80 words, signed 'The Shop Team'). Run 1: 102 words, unsigned → back to the crew once. Run 2: 45 words, signed → done." },
      ],
    },
    {
      title: "Observability with LangSmith",
      subtitle: "See every agent step, prompt, tool call and token count",
      demo: S + "6_7_crewai_observability.py",
      split: [1, 1.1],
      left: [
        { type: "steps", items: [
          { title: "Sign up at smith.langchain.com" },
          { title: "Create a tracing project", text: "Tracing → New → market-research-crew" },
          { title: "Add the settings to .env" },
          { title: "Run the crew and open the trace" },
        ] },
      ],
      right: [
        { type: "code", caption: ".env", code:
`LANGSMITH_TRACING="true"
LANGSMITH_ENDPOINT="https://api.smith.langchain.com"
LANGSMITH_API_KEY="your api key"
LANGSMITH_PROJECT="market-research-crew"` },
      ],
    },
    {
      title: "Exercise: A Library Crew",
      subtitle: "Practise this session on WorldReads Library – the problems and a starter file, no solution",
      demo: S + "6_8_exercise_library.py   (exercise – no solution given)",
      split: [1.15, 1],
      left: [
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Two agents", text: "Catalogue Clerk (tool) -> Reply Writer (context)" },
          { title: "A decision your code can use", text: "output_pydantic: a RenewalDecision" },
          { title: "A manager", text: "The same request with a Head Librarian as manager" },
          { title: "A Flow", text: "Opening hours from a dict; everything else to the crew" },
        ] },
      ],
      right: [
        { type: "code", caption: "To get started", size: 10, code: "cd code/library_case\npython create_library_db.py   # once\n\n\"Hi, this is Aiko Tanaka. Can I\n renew Sapiens once more?\"\n  -> renewed twice already\n  -> the reply must say no and\n     offer the alternative" },
        { type: "text", size: 10.5, color: "slate", text: "Members, rules and today's date: `code/library_case/README.md`." },
      ],
    },
    {
      kind: "summary",
      title: "Session 6 Summary",
      subtitle: "What you built today",
      built: [
        { tag: "6_1", title: "A first crew", text: "One agent, one task: a reply to Asha" },
        { tag: "6_2", title: "Context and memory", text: "Hand-offs inside a run, recall across runs" },
        { tag: "6_3", title: "A Flow", text: "@start, @router and @listen: call the crew only for support questions" },
        { tag: "6_4", title: "Hierarchical crew", text: "A Support Manager delegating to specialists" },
        { tag: "6_6", title: "Guardrails", text: "Task guardrails; house rules checked around a crew" },
      ],
      takeaways: [
        "A crew is about who works; a flow is about what happens next",
        "Clear roles, goals and expected outputs make agents dependable",
        "Use a manager agent only when the work really needs judgement",
        "Context passes work inside a run; memory carries it across runs",
        "Trace everything – multi-agent bugs are hard to see otherwise",
      ],
      next: "Session 7: Microsoft Agent Framework and AutoGen",
    },
  ],
};
