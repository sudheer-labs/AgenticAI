# Intelligent Research Assistant & Dynamic Chunker

An autonomous, single-agent research assistant built in Python for practice and experimentation. The system accepts a broad user query, intelligently determines if it needs to fetch live data using a web search tool, filters out web scraping noise/footers using an adaptive LLM-driven chunker, and generates a concise, grounded summary.

## 🚀 Key Features Demonstrated
* **Agentic Tool Use:** Prompts an LLM to output a structured routing contract (`TOOL = {...}`) to seamlessly execute Python functions when external data is required.
* **Next-Gen Responses API:** Utilizes OpenAI’s streamlined `llm_client.responses.create` interface for simplified input-output structures.
* **Dynamic Agentic Chunking:** Implements an intelligent document cutoff mechanism via structured outputs (`beta.chat.completions.parse`) to dynamically distinguish raw article contents from trailing boilerplate noise (footers, menus, social links).
* **Web Scrape Sanitization:** Automates regex-based cleaning of raw markdown to eliminate redundant images, bold formatting markers, and excessive whitespace before analysis.

---

## 🛠️ Architecture Workflow

[User Query] ──► [LLM Agent Loop] ──► (Needs Search?)
│
├──► YES ──► [Tavily Web Search] ──► [Regex Markdown Sanitizer]
│                                             │
│                                             ▼
│                                 [Dynamic Agentic Chunker]
│                                             │
│                                             ▼
└──► NO ◄─────────────────────────── [Clean Filtered Text]
│
▼
[Final Summary]

🚀 Future Roadmap: Extension Tasks (Multi-Agent Scaling)
To evolve this single-agent practice file into a production-grade platform, the following extension tasks are planned using a centralized Orchestrator-Worker pattern:

                       ┌─► Web Search Agent (Tavily Tool) ────┐
                       │                                      │
User ─► Orchestrator ──┼─► Code Analysis Agent (GitHub Tool) ─┼─► State Aggregator ─► Final Summary
                       │                                      │
                       └─► Market Data Agent (Finance Tool) ──┘

Research & Discovery Agent: Equipped exclusively with the search tool (Tavily) to scan the open web[cite: 1].

Technical Deep-Dive Agent: Equipped with code-parsing tools to extract repository details from places like GitHub or Hugging Face.

Data Integrity Agent: Equipped with the dynamic_agentic_chunker to isolate, sanitize, and validate clean text before passing it forward.

---

## 📁 File Structure

* `main.py`: The entry point managing env variables, execution logic, tool triggering, and orchestrating the agent interaction loop.
* `chunker.py`: Houses the semantic data cleaning pipeline, leveraging structured Pydantic schemas to find the boundary limits of scraped noise.
* `requirements.txt`: Project dependencies including OpenAI, LangChain ecosystems, and the Tavily client.

---

## ⚙️ Setup & Installation

### 1. Clone & Install Dependencies
Ensure you have Python 3.10+ installed, then run:
```bash
pip install -r requirements.txt
2. Environment Configuration
Create a .env file in the root directory and append your API keys:

Code snippet
OPENAI_API_KEY="your-openai-api-key"
TAVILY_API_KEY="your-tavily-api-key"
3. Run the Assistant
Bash
python main.py
💡 Key Design Decisions Explained (For Interviews)
Why use llm_client.responses.create over old Chat Completions?
The codebase uses the modern Responses API format to flatten inputs (instructions, input) and abstract away highly nested message history loops (choices[0].message.content). This mirrors production patterns designed for direct programmatic interaction.

Why use an LLM-driven cutoff in chunker.py?
Traditional token-splitting or raw recursive character chunking accidentally captures website headers, cookie banners, and endless navigation lists. By mapping the layout structure to a lightweight model (gpt-4o-mini) via a Pydantic DocumentCutoff schema, the agent identifies the exact point where editorial news ends and marketing footers begin, ensuring your final summary context remains 100% pure.