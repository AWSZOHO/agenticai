const S = "session_8/";
const RAGAS = S + "8_9_ragas_evaluation.py";

module.exports = {
  section: "Session 8 – Agentic RAG and GraphRAG",
  slides: [
    {
      kind: "opener",
      eyebrow: "Session 8",
      title: "Agentic RAG and GraphRAG for Agents",
      subtitle: "When simple retrieve-then-generate is not enough: smarter retrieval, self-checking, graphs – and how to measure it",
      goals: [
        { icon: "FaTriangleExclamation", title: "Diagnose why RAG fails", text: "missed retrieval, noise, hallucination, fragmentation" },
        { icon: "FaRobot", title: "Let an agent drive retrieval", text: "adaptive strategies, Self-RAG, corrective RAG" },
        { icon: "FaRankingStar", title: "Improve what reaches the LLM", text: "reranking and hybrid keyword + semantic search" },
        { icon: "FaCircleNodes", title: "Connect facts and measure quality", text: "GraphRAG, multi-hop reasoning, RAGAS metrics" },
      ],
      agenda: [
        "RAG failure modes and advanced approaches",
        "Traditional RAG vs agentic RAG",
        "Retrieval + reasoning",
        "Self-RAG",
        "Corrective RAG (CRAG)",
        "Re-ranking retrieved chunks",
        "Hybrid search",
        "GraphRAG",
        "Multi-hop reasoning",
        "Evaluating RAG with RAGAS",
        "Exercise: the WorldReads Library",
      ],
    },
    {
      title: "How RAG Fails",
      subtitle: "Five failure modes to recognise before reaching for a fix",
      demo: "Concept",
      blocks: [
        { type: "table", size: 9.5, widths: [1.45, 2.3, 2.35, 2.4], head: ["Failure", "What happens", "Common causes", "Example"], rows: [
          ["Missed retrieval", "The answer is in the knowledge base but isn't retrieved", "Poor query wording, weak embeddings, top-k too small", "Policy has the ATM withdrawal limit; unrelated card-security chunks come back"],
          ["Irrelevant context", "Retrieved chunks aren't relevant enough", "Low retrieval precision, too much top-k, no reranking", "Refund question; shipping and warranty chunks retrieved"],
          ["Hallucination", "The LLM states facts the context doesn't support", "Missing information, model assumptions, overconfidence", "Context: refunds in 5 business days. LLM: \"…and you'll receive an email confirmation\""],
          ["Lost in the middle", "The right chunk is retrieved but buried among others", "Too much context, poor ordering", "The key clause sits at position 7 of 10 and is ignored"],
          ["Fragmentation", "The answer is split across chunks", "Naive fixed-size chunking, no overlap", "A rule and its exception land in different chunks"],
        ] },
      ],
    },
    {
      title: "The Advanced-RAG Toolbox",
      subtitle: "Common techniques, each aimed at a specific weakness – this session demos most of them",
      demo: "Concept",
      blocks: [
        { type: "tiles", cols: 4, size: 10, items: [
          { icon: "FaRobot", title: "Agentic RAG", text: "An agent decides what, how and when to retrieve" },
          { icon: "FaRotateRight", title: "Self-RAG", text: "Checks its draft answer; regenerates if unsupported" },
          { icon: "FaGlobe", title: "Corrective RAG", text: "Falls back to web search when local fails" },
          { icon: "FaRankingStar", title: "Reranking", text: "A stronger model re-orders the chunks" },
          { icon: "FaLightbulb", title: "HyDE", text: "Embed a hypothetical answer, search with it" },
          { icon: "FaClone", title: "Query expansion", text: "Several rewrites of the question" },
          { icon: "FaCircleNodes", title: "GraphRAG", text: "Entities and relationships as a graph" },
          { icon: "FaShuffle", title: "Hybrid RAG", text: "Combine keyword and vector search" },
          { icon: "FaStairs", title: "Multi-hop", text: "Chain several facts to one answer" },
          { icon: "FaBrain", title: "Retrieval + reasoning", text: "Compute and decide on retrieved facts" },
          { icon: "FaGaugeHigh", title: "RAGAS", text: "Measure retrieval and answer quality" },
          { icon: "FaShieldHalved", title: "Grounding checks", text: "Every claim backed by context" },
        ] },
      ],
    },
    {
      title: "Traditional RAG vs Agentic RAG",
      subtitle: "A fixed pipeline vs an agent that plans its retrieval",
      demo: S + "8_1_traditional_vs_agentic_rag.py",
      blocks: [
        { type: "compare", size: 11.5, cols: [
          { title: "Traditional RAG", color: "slate", items: ["Fixed retrieval pipeline", "Retrieves once", "One LLM call", "No planning; follows a predefined sequence", "Simple architecture", "Best for straightforward Q&A"] },
          { title: "Agentic RAG", color: "teal", items: ["Intelligent, dynamic workflow", "Retrieves as many times as needed", "Several reasoning steps", "Plans, then chooses the best path", "Multi-step agent architecture", "Best for complex problem solving"] },
        ] },
      ],
    },
    { kind: "image", src: "traditional_vs_agentic_rag.png", alt: "Traditional RAG vs agentic RAG flow", demo: S + "8_1_traditional_vs_agentic_rag.py" },
    {
      title: "Adaptive Retrieval Strategies",
      subtitle: "An agentic system picks how to retrieve – including not retrieving at all",
      demo: S + "8_1_traditional_vs_agentic_rag.py",
      blocks: [
        { type: "tiles", cols: 3, items: [
          { icon: "FaForwardFast", title: "Skip retrieval", text: "Answer directly when existing knowledge is enough" },
          { icon: "FaMagnifyingGlass", title: "Single retrieval", text: "Retrieve once for simple factual questions" },
          { icon: "FaRotate", title: "Iterative retrieval", text: "Fetch more when the first pass isn't enough" },
          { icon: "FaPenToSquare", title: "Query reformulation", text: "Rewrite the question for better search" },
          { icon: "FaLayerGroup", title: "Multi-source", text: "Combine the FAQ knowledge base and web search" },
          { icon: "FaScrewdriverWrench", title: "Tool-based", text: "Pick the right tool for the request" },
        ] },
      ],
    },
    {
      title: "Retrieval + Reasoning",
      subtitle: "Retrieval supplies the facts; reasoning uses them to solve the user's problem",
      demo: S + "8_2_loan_eligibility_rag_reasoning.py",
      blocks: [
        { type: "callout", eyebrow: "The question", text: "\"Can I get a ₹50 lakh home loan? My salary is ₹18 lakh a year, I already have a car loan, and my credit score is 760.\"" },
        { type: "compare", size: 11, cols: [
          { title: "Retrieval finds", color: "navy", items: ["Loan eligibility policy", "Current interest rates", "Customer profile and existing loans", "Credit-score rules, RBI lending rules"] },
          { title: "Reasoning does", color: "coral", items: ["Calculates the debt-to-income ratio", "Checks credit-score eligibility", "Applies the policy rules", "Works out the maximum amount and suitable options"] },
        ] },
      ],
    },
    {
      title: "Self-RAG: Don't Trust the First Draft",
      subtitle: "Search → draft → a stronger model checks the draft → search for what is missing → rewrite",
      demo: S + "8_3_self_rag.py",
      blocks: [
        { type: "flow", loop: "not backed? search for what is missing (at most 2 times)", items: [
          { icon: "FaUser", label: "Question", caption: "Spilled tea on a 3-month-old keyboard – free replacement?" },
          { icon: "FaMagnifyingGlass", label: "Search", caption: "The shop's help centre (shop_kb.py)" },
          { icon: "FaFileLines", label: "Draft", caption: "A first answer from what was found" },
          { icon: "FaScaleBalanced", label: "Check (gpt-4o)", caption: "Every claim backed by the found text?", color: "coral" },
          { icon: "FaRotateRight", label: "Rewrite", caption: "With the newly found statement", color: "teal" },
        ] },
        { type: "code", size: 8.5, caption: "Our run", code:
`DRAFT    ... due to liquid damage, it would not be eligible for a free replacement ...
CHECK    ok=False - search for: Liquid damage warranty policy
FOUND +  Physical damage, liquid damage and damage from a power surge are not covered ...
REWRITE  Liquid damage is not covered by the warranty, so we cannot replace it for free.
CHECK    ok=True` },
      ],
    },
    {
      title: "Corrective RAG (CRAG)",
      subtitle: "When local knowledge fails, fall back to the web instead of guessing",
      demo: S + "8_4_corrective_rag.py",
      blocks: [
        { type: "cols", ratio: [1.15, 1], cols: [
          [{ type: "tree", boxW: 1.5, labels: ["", "", "how many are relevant?", ""], rows: [["Question"], ["Retrieve from the vector DB"], [{ label: "Grade the documents", fill: "coral" }], [{ label: "All: KB only", fill: "teal" }, { label: "Some: KB + web", fill: "slate" }, { label: "None: web only", fill: "navy" }], ["Generate the answer"]] }],
          [
            { type: "bullets", size: 11, items: ["CRAG grades each found statement first", "\"Is delivery free if my order is Rs. 1,200?\" → 1 of 3 useful → help centre: yes, free", "\"What does a Logitech M240 mouse cost in India?\" → 0 of 3 useful → web search (Tavily): Rs. 995", "Plain RAG just said the text does not give the cost"] },
            { type: "callout", eyebrow: "Self-RAG vs CRAG", text: "Self-RAG grades the generated answer; CRAG grades the retrieved documents and can change source." },
          ],
        ] },
      ],
    },
    {
      title: "HyDE and Multi-Query: Better Searches",
      subtitle: "Customers write casually; the help centre is written formally – so change the question before searching",
      demo: S + "8_4b_hyde_and_multi_query.py",
      blocks: [
        { type: "compare", size: 11, cols: [
          { title: "HyDE – search with a made-up answer", color: "navy", items: ["The LLM writes a fake answer in policy words", "It doesn't have to be right – only sound like the help centre"] },
          { title: "Multi-query – search with 3 rewordings", color: "teal", items: ["\"Is this repair covered under your warranty provisions at no charge?\" + 2 more", "Keep everything any version finds"] },
        ] },
        { type: "code", size: 8.5, caption: "Our run: \"My mouse keeps disconnecting. Is that something you fix for free?\"", code:
`PLAIN SEARCH  repaired by KeyFix | 6-month warranty | mouse pads cannot be returned
HyDE SEARCH   Manufacturing defects are repaired or replaced free of charge during
              the warranty period.
MULTI-QUERY   new: Manufacturing defects are repaired or replaced free of charge ...` },
      ],
    },
    {
      title: "Reranking Retrieved Chunks",
      subtitle: "The most similar entry is not always the most relevant one",
      demo: S + "8_5_reranking.py",
      blocks: [
        { type: "chain", items: ["Query", "Vector search", "Top 10 entries", "Reranker", "Best 3", "LLM"], highlight: [3] },
        { type: "table", size: 10.5, widths: [0.5, 2.6, 2.6], head: ["#", "\"The keyboard I got has a stuck key\" – vector search", "After reranking"], rows: [
          ["1", "How do I reset my password?  ← \"key\"", "**I received a damaged product ✓**"],
          ["2", "How do I delete my account?", "I received the wrong item"],
          ["3", "I received the wrong item", "How do I return a product?"],
        ] },
        { type: "text", size: 11, color: "slate", text: "A cross-encoder (the local `mxbai-rerank-xsmall-v1`, no API key) reads the query and each entry together. Test it: for \"monthly instalments\" it pushed \"Can I pay in EMIs?\" from 1st to 3rd." },
      ],
    },
    {
      title: "Hybrid Search",
      subtitle: "Combine methods so each one covers the other's blind spot",
      demo: S + "8_6_hybrid_search.py",
      blocks: [
        { type: "cols", cols: [
          [
            { type: "table", size: 10, widths: [1.6, 1.25, 1.25, 0.6, 0.6], firstBold: false, head: ["Customer types", "Keyword (BM25)", "Meaning", "50/50", "RRF"], rows: [
              ["\"How do I cancel my order?\"", "✓", "✓", "✓", "✓"],
              ["\"a bill for my company\"", "✗ no match", "✓ GST invoice", "✓", "✓"],
              ["\"NEFT\"", "✓ COD refund", "✗ Card declined", "✓", "✗ tie"],
            ] },
          ],
          [
            { type: "bullets", size: 11, items: [
              "Each retriever ranks the 48 FAQ entries on its own",
              "**Weighted:** α · meaning score + (1 – α) · keyword score",
              "**Reciprocal Rank Fusion:** score = Σ 1 / (k + rank in each list)",
              "RRF sees ranks, not strengths – it tied on NEFT",
            ] },
          ],
        ] },
      ],
    },
    {
      title: "GraphRAG: Connecting Facts Across Documents",
      subtitle: "Extract entities and relationships into a knowledge graph instead of treating chunks as isolated",
      demo: S + "8_7_graph_rag.py",
      split: [1.2, 1],
      left: [
        { type: "text", text: "**\"In which cities can I get my mouse repaired?\"**", size: 11.5 },
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Extract once", text: "An LLM turns each help-centre statement into (thing, relation, thing) facts: 110 things, 99 links" },
          { title: "Build the graph", text: "Those facts become a networkx graph" },
          { title: "Find the start", text: "The thing the question names: mouse" },
          { title: "Walk outward", text: "Follow its links two steps: mouse → KeyFix → workshops" },
        ] },
      ],
      right: [
        { type: "tree", boxW: 2.1, size: 10.5, rows: [[{ label: "mouse", fill: "navy" }], [{ label: "KeyFix", fill: "teal" }], ["Pune, Mumbai, Nashik"]] },
        { type: "text", size: 10.5, color: "slate", text: "Plain search: \"The text does not specify any cities.\" No statement says mouse and Pune together – only the link through KeyFix does." },
      ],
    },
    {
      title: "Multi-Hop Reasoning",
      subtitle: "Follow several facts to reach an answer no single chunk contains",
      demo: S + "8_8_multi_hop_reasoning.py",
      blocks: [
        { type: "callout", eyebrow: "Question", text: "\"My EMI laptop reached your warehouse today. At most how many working days until the EMIs stop?\"" },
        { type: "flow", loop: "at most 4 hops", items: [
          { icon: "FaMagnifyingGlass", label: "Search", caption: "For the current query" },
          { icon: "FaBrain", label: "Decide", caption: "What ONE fact is still missing?", color: "coral" },
          { icon: "FaRoute", label: "Next hop", caption: "Search for that fact" },
          { icon: "FaReply", label: "Answer", caption: "From everything collected", color: "teal" },
        ] },
        { type: "code", size: 8.5, code:
`ONE SEARCH  ... at most, it will take 7 working days               <- wrong
[hop 1] + the bank cancels the remaining EMIs once the refund is processed
[hop 2] + Refunds are processed within 5 to 7 working days after ... inspected
[hop 3] + Returned products are inspected ... within 2 working days of arrival
MULTI-HOP   2 days (inspection) + 7 days (refund) = 9 working days` },
      ],
    },

    // ---------------------------------------------------------------- RAGAS
    {
      title: "Evaluating RAG with RAGAS",
      subtitle: "Retrieval-Augmented Generation Assessment – scores retrieval and generation, no manual labelling",
      demo: RAGAS,
      blocks: [
        { type: "cards", size: 10.5, items: [
          { icon: "FaBullseye", title: "Faithfulness", tag: "Accuracy", lines: ["Did the LLM make things up?", "Every claim must be backed by the context"] },
          { icon: "FaComments", title: "Answer relevancy", tag: "Relevance", lines: ["Did the LLM answer the question that was asked?"] },
          { icon: "FaFilter", title: "Context precision", tag: "Usefulness", lines: ["Was most of what we retrieved actually useful?"] },
          { icon: "FaListCheck", title: "Context recall", tag: "Completeness", lines: ["Did we retrieve everything the answer needed?"] },
        ] },
      ],
    },
    { kind: "image", src: "ragas_pipeline.png", alt: "RAGAS evaluation of a RAG pipeline", demo: RAGAS },
    {
      title: "RAGAS Metrics, Worked Through",
      subtitle: "\"What is the warranty on a mouse, and when are refunds processed?\" – finding 1 statement vs 3 (our run)",
      demo: RAGAS,
      blocks: [
        { type: "table", size: 11, widths: [2.2, 2.6, 1.6], head: ["Score", "Find 1 statement", "Find 3 statements"], rows: [
          ["Faithfulness", "1.0", "1.0"],
          ["Answer relevancy", "0.75", "0.89"],
          ["Context precision", "1.0", "1.0"],
          ["Context recall", "**0.5** – the refund rule was not found", "1.0"],
        ] },
        { type: "callout", eyebrow: "Read the scores", text: "Find 1 answered \"Refund details are not specified\": faithful, but incomplete. Recall was low, so the search was the problem – finding more fixed it." },
      ],
    },
    {
      title: "Exercise: Smarter Retrieval for the Library",
      subtitle: "Practise this session on WorldReads Library – the problems and a starter file, no solution",
      demo: S + "8_10_exercise_library.py   (exercise – no solution given)",
      split: [1.15, 1],
      left: [
        { type: "steps", size: 10.5, titleSize: 11, gap: 0.08, items: [
          { title: "Where plain RAG fails", text: "k=1 misses the child-card rule" },
          { title: "Self-RAG", text: "Check what is missing, search again" },
          { title: "Corrective RAG", text: "Nothing relevant? Say \"Not in our rules\"" },
          { title: "GraphRAG", text: "member -> book -> author -> another book -> branch" },
        ] },
      ],
      right: [
        { type: "code", caption: "To get started", size: 10, code: "cd code/library_case\npython create_library_db.py   # once\n\n\"My daughter has a child card and\n returned a book 30 days late -\n what does she pay?\"\n  -> needs the fine rule AND\n     the child rule ($0)" },
        { type: "text", size: 10.5, color: "slate", text: "Members, rules and today's date: `code/library_case/README.md`." },
      ],
    },
    {
      kind: "summary",
      title: "Session 8 Summary",
      subtitle: "What you built today",
      built: [
        { tag: "8_1", title: "Traditional vs agentic RAG", text: "The same question through both pipelines" },
        { tag: "8_3", title: "Self-RAG and CRAG", text: "Grade the answer or the documents; regenerate or use the web" },
        { tag: "8_5", title: "Reranking and hybrid search", text: "A local cross-encoder; BM25 + vectors with rank fusion" },
        { tag: "8_7", title: "GraphRAG and multi-hop", text: "A help-centre knowledge graph; chained searches" },
        { tag: "8_9", title: "RAGAS evaluation", text: "Four scores on the shop help centre" },
      ],
      takeaways: [
        "Name the failure mode before choosing a fix",
        "Agentic RAG decides when, what and how often to retrieve",
        "Rerank – similar is not the same as relevant",
        "Graphs answer questions that span documents",
        "Measure with RAGAS before and after every change",
      ],
      next: "Session 9: Deep Agents – Reflection, Planning and Long-Term Memory",
    },
  ],
};
