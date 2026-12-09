# Winter AI Project: Context-Engineered Study Assistant over MCP

**Owner:** Akshat Gupta
**Timeline:** Winter vacation, December 2026 (about 4 weeks, starting 9 Dec)
**Focus areas:** Context engineering, MCP (Model Context Protocol), evals

---

## 1. Project in one line

Build an **MCP server over my own course notes and slides**. Use **context engineering** to improve, step by step, what the AI gets to see, and use **evals** to measure whether each change actually helped.

The question that drives the whole project:
> *"What should go into the model's context, and how do I know it helped?"*

---

## 2. Why this project

- **It builds on existing models.** It uses API models (free tiers) instead of running large models locally. The goal is learning *ways of using AI*, not model internals.
- **It matches current trends.** Context engineering (designing what information the model sees), MCP (the standard way to connect AI to tools and data) and rigorous evals are among the most talked-about topics in AI engineering right now. RAG is now seen as one part of context engineering.
- **The result can be measured.** The final output includes a results table showing which change improved which metric and by how much. That shows engineering skill, not just wiring things together.

---

## 3. Key concepts

### Context engineering
Deciding exactly what goes into the model's context window:
- **What goes in:** system instructions, retrieved documents, tool definitions, conversation history, memory
- **Retrieval quality:** chunking, hybrid search (keywords plus vectors), reranking
- **Compression:** summarizing history, trimming tool outputs, compaction
- **Ordering and format:** models pay most attention to the start and end of the context ("lost in the middle"); structure with sections or XML tags
- **Memory:** what to store across sessions and when to bring it back

### MCP (Model Context Protocol)
- **Architecture:** a host/client (an AI app such as Claude Desktop or an IDE) connects to MCP servers
- **What a server exposes:** tools (actions), resources (data) and prompts (templates)
- **Tool design:** clear names, descriptions and inputs, since badly described tools confuse models

### Evals
- **Test set:** 30–50 realistic questions from my notes, each with a known answer and source chunk
- **Retrieval metric:**
  $$\text{recall@}k = \frac{\#\text{ relevant chunks in top } k}{\#\text{ relevant chunks total}}$$
- **Answer quality:** faithfulness (supported by the retrieved context?), correctness and relevance, graded by an LLM-as-judge
- **Agent evals:** did it pick the right tool and complete the task?
- **The habit:** change one thing, rerun the evals, compare

---

## 4. Constraints and setup

- **Laptop:** Windows, 16 GB DDR5 RAM, NVIDIA RTX 2050 (4 GB VRAM)
- **Models:** use API free tiers (for example Gemini, Groq or OpenRouter free models) for generation and judging
- **Embeddings:** a small local embedding model (~100–500 MB) fits easily, or use an API
- **Language:** Python (official MCP Python SDK / FastMCP)
- **Tip:** WSL2 is handy for Linux-style tooling on Windows

---

## 5. Pre-work: intuition (today, about 2–3 hours)

1. **RAG basics:** "What is Retrieval-Augmented Generation (RAG)?" by IBM Technology (search YouTube)
2. **Context Engineering Clearly Explained** by Tina Huang: https://www.youtube.com/watch?v=jLuwLJBQkIs
3. **Context Engineering, the hottest skill in AI** (Prompt Engineering channel), on how contexts fail: https://www.youtube.com/watch?v=ioOHXt7wjhM
4. **Context engineering for agents** (LangChain and Manus), the deep dive: https://www.youtube.com/watch?v=6_BcCthVvb8
5. **MCP Explained in 20 Minutes** by Shaw Talebi (search YouTube), which builds a Python MCP server and connects it to Claude Desktop
6. **How to Build an MCP Server** by IBM Technology: https://www.youtube.com/watch?v=EyYJI8TPIj8
7. **Beginner's Guide to RAG Evaluation** by Prof. Tom Yeh (Langfuse + Ragas): https://www.youtube.com/watch?v=2fqs8Nlh5UI
8. *Optional reference:* the freeCodeCamp course on building MCP servers with FastMCP

While watching, note techniques worth testing (reranking, compression, chunk size and so on). They become the experiment list.

---

## 6. Week-by-week plan

### Week 1: Baseline RAG and the eval set
- Collect and clean the course notes and slides (convert PDFs and slides to text)
- Build a **basic retrieval pipeline**: fixed-size chunking → embeddings → vector store (FAISS or Chroma) → top-k search
- Write the **eval set**: 30–50 questions with expected answers and source chunks
- Implement the metrics: recall@k for retrieval, and LLM-as-judge for faithfulness and correctness
- **Deliverable:** baseline numbers (the "before" row of the results table)

### Week 2: Context engineering experiments
Change **one thing at a time**, rerun the evals after each change and log the results:
- Chunking strategy (size, overlap, splitting by heading or section)
- Hybrid search (BM25 keywords plus vectors, combined with Reciprocal Rank Fusion)
- Reranking (cross-encoder or LLM reranker)
- Context formatting and ordering (structure, citations, putting the best chunks first)
- **Deliverable:** results table showing each technique against each metric

### Week 3: Wrap it as an MCP server
- Build an MCP server (Python SDK / FastMCP) exposing:
  - **Tool:** `search_notes(query, k)` → returns the best chunks with sources
  - **Resource:** browse notes by course or lecture
  - **Prompt (optional):** a "quiz me on topic X" template
- Test with the **MCP Inspector**, then connect to an MCP-compatible client and use it to study
- Write good tool names and descriptions, and check whether the model picks the right tool (an agent eval)
- **Deliverable:** a working MCP server used from a real AI client

### Week 4: Advanced context, polish and write-up
- Try **compression**: summarize or trim the retrieved context, and measure the effect on quality and token count
- Optional: **agentic retrieval** (the model decides when to search and refines its queries) or simple memory across sessions
- Final eval run, then pick the best configuration
- **Write-up:** GitHub repo with a README covering the architecture, the eval methodology, the full results table and lessons learned
- **Deliverable:** finished repo and write-up (strong resume and interview material)

---

## 7. Final deliverables checklist

- [ ] Retrieval pipeline over my course notes
- [ ] Eval set (30–50 questions) and an automated eval script
- [ ] Results table: baseline compared with each context-engineering technique
- [ ] MCP server (tools, resources, optional prompts) tested with the Inspector and a real client
- [ ] Compression / agentic-retrieval experiment
- [ ] GitHub repo with a README and write-up

---

## 8. Stretch ideas (if time allows)

- GraphRAG: build a knowledge graph of courses, topics and prerequisites
- LLM-as-judge calibration: check the judge's scores against my own grading on a sample
- Semantic caching for repeated questions
- Long-term memory of which topics I've studied or got wrong
