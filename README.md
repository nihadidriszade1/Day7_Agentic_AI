# 🤖 Multi-Agent AI Research Crew

A **Streamlit-powered** multi-agent research and content generation system built with [CrewAI](https://www.crewai.com/). Two autonomous AI agents collaborate in sequence — a **Research Analyst** gathers insights from the web, then a **Content Strategist** transforms them into a polished, professional report.

---

## ✨ Features

- **Autonomous Multi-Agent Workflow** — Two specialized AI agents working in a sequential pipeline.
- **Live Web Research** — Uses DuckDuckGo search to find up-to-date information on any topic.
- **Professional Report Generation** — Outputs a structured markdown report with executive summary, key findings, trends, risks, and future outlook.
- **Streamlit UI** — Clean, interactive web interface with sidebar configuration.
- **Groq LLM Integration** — Powered by Groq's blazing-fast `llama-3.3-70b-versatile` model.

## 🏗️ Architecture

```
User Input (Topic)
       │
       ▼
┌──────────────────────┐
│  Research Analyst     │  ← Agent 1: Searches the web, collects data
│  (DuckDuckGo Search) │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│  Content Strategist   │  ← Agent 2: Writes a polished final report
│  (Technical Writer)   │
└──────────┬───────────┘
           │
           ▼
     📄 Final Report
```

## 📋 Prerequisites

- **Python 3.10+**
- A **Groq API Key** — get one free at [console.groq.com](https://console.groq.com/)

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/nihadidriszade1/Day7_Agentic_AI.git
cd day7
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

### 5. Use the app

1. Enter your **Groq API Key** in the sidebar.
2. Type a **research topic** (e.g., *"The Future of AI Agents in Business Automation"*).
3. Click **🚀 Run AI Crew** and wait for the agents to complete their work.
4. Read the generated **professional report** directly in the browser.

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `crewai` | Multi-agent orchestration framework |
| `crewai-tools` | Base tool classes for CrewAI agents |
| `langchain-groq` | Groq LLM integration via LangChain |
| `streamlit` | Web UI framework |
| `ddgs` | DuckDuckGo search library |
| `setuptools` | Build utilities |

## 📁 Project Structure

```
day7/
├── app.py              # Main application (agents, tasks, UI)
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── LICENSE             # MIT License
└── .gitignore          # Git ignore rules
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

> **Day 7** of the 30 Day Challenge 🔥
