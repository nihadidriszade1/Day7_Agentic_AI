import os
import streamlit as st
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import BaseTool
from ddgs import DDGS

# -----------------------------
# CUSTOM DUCKDUCKGO SEARCH TOOL
# -----------------------------
class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = "Search the internet for information using DuckDuckGo. Input should be a search query string."

    def _run(self, query: str) -> str:
        try:
            results = DDGS().text(query, max_results=5)
            output = ""
            for r in results:
                output += f"Title: {r['title']}\n"
                output += f"URL: {r['href']}\n"
                output += f"Snippet: {r['body']}\n\n"
            return output if output else "No results found."
        except Exception as e:
            return f"Search error: {str(e)}"

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Multi-Agent AI Research Crew",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Agent AI Research Crew")

st.markdown("""
Avtonom AI agentlərdən ibarət research + content generation sistemi.

### Workflow:
Research Analyst → Content Strategist → Final Report
""")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("⚙️ Configuration")

groq_api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    help="Groq API açarınızı daxil edin"
)

research_topic = st.sidebar.text_area(
    "Research Topic",
    placeholder="Example: The Future of AI Agents in Business Automation",
    height=150
)

run_button = st.sidebar.button("🚀 Run AI Crew")

# -----------------------------
# RUN
# -----------------------------
if run_button:
    if not groq_api_key:
        st.error("Please enter your Groq API Key.")
        st.stop()

    if not research_topic:
        st.error("Please enter a research topic.")
        st.stop()

    try:
        # -----------------------------
        # LLM (CrewAI native)
        # -----------------------------
        os.environ["GROQ_API_KEY"] = groq_api_key
        llm = LLM(
            model="groq/llama-3.3-70b-versatile",
            temperature=0.3
        )

        # -----------------------------
        # TOOL
        # -----------------------------
        search_tool = DuckDuckGoSearchTool()

        # -----------------------------
        # AGENT 1
        # -----------------------------
        research_agent = Agent(
            role="Senior Research Analyst",
            goal=f"Find accurate and up-to-date insights about: {research_topic}",
            backstory="""
You are a senior research analyst with strong expertise in technology,
AI systems, and business innovation.

Your job:
- find high quality insights
- identify trends
- collect statistics
- analyze risks
- discover future opportunities
""",
            tools=[search_tool],
            verbose=True,
            allow_delegation=False,
            llm=llm
        )

        # -----------------------------
        # AGENT 2
        # -----------------------------
        writer_agent = Agent(
            role="Tech Content Strategist",
            goal="Transform research into a professional final report",
            backstory="""
You are an expert technical writer and content strategist.

Your strength:
- convert raw data into polished reports
- technical writing
- storytelling
- executive summaries
- markdown formatting
""",
            verbose=True,
            allow_delegation=False,
            llm=llm
        )

        # -----------------------------
        # TASK 1
        # -----------------------------
        research_task = Task(
            description=f"""
Perform deep research on:

TOPIC:
{research_topic}

Include:
1. Core concept
2. Latest trends
3. Real-world use cases
4. Risks and challenges
5. Future predictions
6. Important statistics
""",
            expected_output="""
Structured bullet-point research notes with:
- insights
- statistics
- use cases
- risks
- predictions
""",
            agent=research_agent
        )

        # -----------------------------
        # TASK 2
        # -----------------------------
        writing_task = Task(
            description="""
Use the research findings to create a final professional markdown report.

It must be:
- readable
- structured
- engaging
- professional
- LinkedIn-post quality
""",
            expected_output="""
# Title
## Executive Summary
## Key Findings
## Trends & Innovations
## Challenges & Risks
## Future Outlook
## Final Conclusion
""",
            agent=writer_agent
        )

        # -----------------------------
        # CREW
        # -----------------------------
        crew = Crew(
            agents=[research_agent, writer_agent],
            tasks=[research_task, writing_task],
            process=Process.sequential,
            verbose=True
        )

        # -----------------------------
        # EXECUTION
        # -----------------------------
        st.subheader("🧠 AI Agents Working...")

        with st.spinner("Please wait... AI Crew is working..."):
            result = crew.kickoff()

        # -----------------------------
        # OUTPUT
        # -----------------------------
        st.success("✅ Task completed successfully!")

        st.subheader("📄 Final Report")
        st.markdown(result)

    except Exception as e:
        st.error(f"Error: {str(e)}")