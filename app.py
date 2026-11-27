
import json
import re
from datetime import datetime
from typing import Any
import streamlit.components.v1 as components

import streamlit as st

from src.agents.agents import (
    built_reader_agent,
    built_search_agent,
    critic_chain,
    writer_chain,
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="NEXORA | Research Intelligence",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# THEME & CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #090d18;
    --sidebar: #0d1321;
    --card: #121b2c;
    --card-hover: #19253a;
    --border: #263550;
    --text: #f0f4ff;
    --muted: #8998b2;
    --purple: #9b8cff;
    --cyan: #59d9ee;
    --green: #50d6a0;
}

.stApp {
    background:
        radial-gradient(ellipse at 80% 0%, rgba(93,75,180,.12), transparent 35%),
        var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--text) !important;
}

p {
    color: #c0cbe0;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 25px;
}

.brand-logo {
    width: 45px;
    height: 45px;
    border-radius: 14px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 24px;
    background: linear-gradient(135deg,#7064ef,#b18bff);
    box-shadow: 0 5px 25px rgba(112,100,239,.3);
}

.brand-name {
    font-size: 20px;
    font-weight: 800;
    color: white;
    font-family: Manrope;
}

.brand-sub {
    font-size: 9px;
    letter-spacing: 2px;
    color: #8d9ab2;
}

.sidebar-label {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.8px;
    color: #667590;
    margin: 5px 0 12px;
}

.nav-item {
    padding: 12px 13px;
    border-radius: 9px;
    color: #aab7ce;
    font-size: 13px;
    margin-bottom: 6px;
}

.nav-active {
    background: linear-gradient(90deg,#24294d,#1a2340);
    border: 1px solid #444779;
    color: #c4bcff;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px;
    border: 1px solid #354064;
    border-radius: 19px;
    background:
        radial-gradient(circle at 90% 20%, rgba(115,91,235,.30), transparent 35%),
        radial-gradient(circle at 65% 100%, rgba(40,185,210,.12), transparent 35%),
        linear-gradient(125deg,#17223b,#101a2c);
    margin-bottom: 25px;
}

.hero-label {
    color: #aaa0ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    font-family: Manrope;
    font-size: 40px;
    line-height: 1.2;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #fff;
    margin-top: 16px;
}

.hero-description {
    font-size: 14px;
    line-height: 1.8;
    color: #aab8d1;
    max-width: 660px;
    margin-top: 14px;
}

.hero-pill {
    display: inline-block;
    margin-top: 23px;
    padding: 8px 13px;
    border: 1px solid #4b527e;
    background: rgba(125,110,245,.12);
    color: #c7beff;
    border-radius: 30px;
    font-size: 11px;
}

.section-heading {
    font-family: Manrope;
    font-size: 19px;
    font-weight: 800;
    color: white;
    margin: 28px 0 5px;
}

.section-caption {
    color: #8594ad;
    font-size: 12px;
    margin-bottom: 17px;
}

.metric-card {
    background: linear-gradient(145deg,#172238,#111a2a);
    border: 1px solid #2b3b57;
    padding: 18px;
    border-radius: 13px;
    min-height: 125px;
    transition: .2s;
}

.metric-card:hover {
    border-color: #7770d5;
    transform: translateY(-2px);
}

.metric-icon {
    font-size: 19px;
}

.metric-label {
    color: #91a0b9;
    font-size: 11px;
    margin-top: 12px;
}

.metric-value {
    color: #f2f5ff;
    font-size: 24px;
    font-weight: 800;
    font-family: Manrope;
    margin-top: 3px;
}

.agent-card {
    background: linear-gradient(145deg,#17243a,#111b2d);
    border: 1px solid #2d405e;
    border-radius: 13px;
    padding: 17px;
    min-height: 135px;
}

.agent-number {
    color: #a18dff;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.agent-icon {
    font-size: 24px;
    margin: 12px 0;
}

.agent-title {
    color: white;
    font-size: 13px;
    font-weight: 800;
}

.agent-desc {
    color: #91a0b9;
    font-size: 11px;
    margin-top: 5px;
}

.stTextInput input {
    background: #111b2d !important;
    color: white !important;
    border: 1px solid #344665 !important;
    border-radius: 10px !important;
    min-height: 48px;
}

.stTextInput input:focus {
    border-color: #9587ff !important;
    box-shadow: 0 0 0 1px #9587ff !important;
}

.stButton > button[kind="primary"],
.stFormSubmitButton > button {
    background: linear-gradient(100deg,#7768ef,#a17af5) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    min-height: 46px;
    box-shadow: 0 5px 20px rgba(126,102,239,.2);
}

.stButton > button[kind="primary"]:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg,#6657dc,#9069e8) !important;
    border: none !important;
}

.stDownloadButton > button {
    background: #202c43 !important;
    color: #dce5fa !important;
    border: 1px solid #3b4e6c !important;
    border-radius: 9px !important;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 16px;
    border-bottom: 1px solid #2b3951;
}

.stTabs [data-baseweb="tab"] {
    color: #a0aec5;
    font-size: 13px;
}

.stTabs [aria-selected="true"] {
    color: #b9afff !important;
    border-bottom: 2px solid #9b8cff !important;
}

[data-testid="stMetric"] {
    background: #141f32;
    padding: 15px;
    border: 1px solid #2b3b55;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #f4f6ff;
}

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: #263550;
}

.footer {
    text-align: center;
    color: #667590;
    font-size: 10px;
    letter-spacing: 1px;
    padding: 35px 0 10px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

def init_state():
    defaults = {
        "history": [],
        "active_run": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def extract_text(output: Any) -> str:

    if isinstance(output, str):
        return output

    if isinstance(output, dict):

        if "content" in output:
            return str(output["content"])

        if "messages" in output and output["messages"]:
            return extract_text(output["messages"][-1])

        return json.dumps(output, indent=2, ensure_ascii=False)

    if hasattr(output, "content"):
        return str(output.content)

    return str(output)


# =========================================================
# RESEARCH PIPELINE
# =========================================================

def run_research_pipeline(topic: str, status: Any) -> dict:

    state = {}

    # SEARCH AGENT
    status.write("🔎 **01 — Search Agent**")
    status.write("Discovering relevant web sources...")

    search_agent = built_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            ("user",
             f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_result"] = extract_text(search_result)

    # READER AGENT
    status.write("📖 **02 — Reader Agent**")
    status.write("Extracting detailed information from relevant websites...")

    reader_agent = built_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_result'][:800]}"
            )
        ]
    })

    state["scraped_content"] = extract_text(reader_result)

    # WRITER CHAIN
    status.write("✍️ **03 — Writer Agent**")
    status.write("Synthesizing findings into a research report...")

    research_combined = (
        f"Search Results:\n{state['search_result']}\n\n"
        f"Detailed Scraped Content:\n{state['scraped_content']}"
    )

    writer_result = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    state["final_report"] = extract_text(writer_result)

    # CRITIC CHAIN
    status.write("🧠 **04 — Critic Agent**")
    status.write("Evaluating quality, accuracy and completeness...")

    critic_result = critic_chain.invoke({
        "report": state["final_report"]
    })

    state["feedback"] = extract_text(critic_result)

    return state


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-logo">◈</div>
        <div>
            <div class="brand-name">NEXORA AI</div>
            <div class="brand-sub">RESEARCH INTELLIGENCE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="nav-item nav-active">◈ &nbsp; Research Studio</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-label" style="margin:10px;">AI AGENTS</div>',
        unsafe_allow_html=True
    )

    sidebar_agents = [
        ("🔎", "Search Agent", "Web discovery"),
        ("📖", "Reader Agent", "Content extraction"),
        ("✍️", "Writer Agent", "Report synthesis"),
        ("🧠", "Critic Agent", "Quality evaluation"),
    ]

    for icon, name, description in sidebar_agents:

        st.markdown(f"""
        <div style="
            padding:12px;
            border-bottom:1px solid #26334a;
        ">
            <div style="font-size:13px;color:#e6eaff;font-weight:700">
                {icon} &nbsp; {name}
            </div>
            <div style="font-size:10px;color:#8494ad;margin-left:28px">
                {description}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background:#142b29;
        border:1px solid #28564b;
        padding:13px;
        border-radius:10px;
        margin:10px 0;
    ">
        <div style="color:#63ddb0;font-size:11px;font-weight:800;">
            ● SYSTEM CONFIGURED
        </div>
        <div style="color:#9bb9b0;font-size:10px;margin-top:5px">
            Groq · Tavily · LangGraph
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("NEXORA AI • VERSION 1.0")


# =========================================================
# HERO SECTION
# =========================================================

components.html("""
<div style="
    background: linear-gradient(135deg, #17223b, #25204b, #102b3d);
    padding: 38px;
    border-radius: 20px;
    border: 1px solid #454477;
    font-family: Arial, sans-serif;
">

    <div style="
        color: #aaa0ff;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 2px;
        margin-bottom: 20px;
    ">
        ✦ &nbsp; AUTONOMOUS RESEARCH WORKSPACE
    </div>

    <div style="
        color: white;
        font-size: 40px;
        font-weight: 800;
        line-height: 1.25;
    ">
        Turn questions into<br>
        <span style="
            background: linear-gradient(90deg, #a79aff, #58d7ed);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        ">
            intelligent insights.
        </span>
    </div>

    <div style="
        color: #b5c2d8;
        font-size: 14px;
        line-height: 1.8;
        margin-top: 18px;
        max-width: 650px;
    ">
        Meet your AI research team. Discover credible information,
        analyze websites, synthesize findings and generate
        professional research reports — all in one workspace.
    </div>

</div>
""", height=290, scrolling=False)

# =========================================================
# METRICS
# =========================================================

st.markdown(
    '<div class="section-heading">Platform Overview</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

metrics = [
    (c1, "🤖", "AI AGENTS", "04"),
    (c2, "🌐", "SEARCH ENGINE", "Tavily"),
    (c3, "⚡", "LLM PROVIDER", "Groq"),
    (c4, "📄", "REPORT FORMAT", "Markdown"),
]

for col, icon, label, value in metrics:

    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

# =========================================================
# RESEARCH INPUT
# =========================================================

st.markdown(
    '<div class="section-heading">Create New Research</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Describe your research objective. Your AI agents will handle the rest.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown("### ✦ What would you like to discover?")

    with st.form("research_form"):

        topic = st.text_input(
            "Research topic",
            placeholder=(
                "e.g. Impact of AI on software developer jobs in 2026"
            ),
            label_visibility="collapsed"
        )

        st.caption(
            "💡 Tip: Specific topics produce more focused research results."
        )

        submitted = st.form_submit_button(
            "🚀  Start AI Research",
            type="primary",
            use_container_width=True
        )


# =========================================================
# EXECUTION
# =========================================================

if submitted:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:

            with st.status(
                "Initializing your AI research team...",
                expanded=True
            ) as status:

                result = run_research_pipeline(topic.strip(), status)

                status.update(
                    label="Research completed successfully!",
                    state="complete",
                    expanded=False
                )

            run_record = {
                "topic": topic.strip(),
                "timestamp": datetime.now().strftime(
                    "%d %b %Y • %I:%M %p"
                ),
                "state": result
            }

            st.session_state.history.append(run_record)
            st.session_state.active_run = run_record

            st.success("Your research report is ready!")

        except Exception as exc:

            st.error("Research pipeline execution failed.")

            with st.expander("View technical error"):
                st.exception(exc)


# =========================================================
# RESEARCH RESULTS
# =========================================================

active_run = st.session_state.active_run

if active_run:

    state = active_run["state"]
    current_topic = active_run["topic"]

    search_result = state["search_result"]
    scraped_content = state["scraped_content"]
    final_report = state["final_report"]
    feedback = state["feedback"]

    st.divider()

    st.markdown(
        '<div class="section-heading">Research Intelligence Report</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"**Research objective:** {current_topic}")

    st.caption(f"Completed: {active_run['timestamp']}")

    safe_slug = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        current_topic.lower()
    )[:40] or "research"

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "⬇️ Download Research Report",
            data=final_report,
            file_name=f"{safe_slug}_report.md",
            mime="text/markdown",
            use_container_width=True
        )

    with col2:

        st.download_button(
            "📦 Download Complete Research Data",
            data=json.dumps(
                {"topic": current_topic, **state},
                indent=2,
                ensure_ascii=False
            ),
            file_name=f"{safe_slug}_research.json",
            mime="application/json",
            use_container_width=True
        )

    # KPIs
    st.markdown("<br>", unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)

    k1.metric("Search Data", f"{len(search_result):,} chars")
    k2.metric("Extracted Data", f"{len(scraped_content):,} chars")
    k3.metric("Report Length", f"{len(final_report):,} chars")
    k4.metric("Review Length", f"{len(feedback):,} chars")

    # CRITIC SCORE
    score_match = re.search(
        r"Score\s*:\s*(\d+(?:\.\d+)?)\s*/\s*10",
        feedback,
        re.IGNORECASE
    )

    if score_match:

        score = float(score_match.group(1))

        st.markdown("### 🧠 Research Quality")

        st.progress(min(score / 10, 1.0))

        st.caption(f"Critic evaluation: {score:g}/10")

    # RESULT TABS
    st.markdown("<br>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄  Final Report",
        "🔎  Search Results",
        "🌐  Extracted Content",
        "🧠  Critic Review"
    ])

    with tab1:

        st.markdown("### Research Report")

        st.markdown(final_report)

        st.download_button(
            "⬇️ Export Markdown",
            data=final_report,
            file_name=f"{safe_slug}_report.md",
            mime="text/markdown"
        )

    with tab2:

        st.markdown("### Web Search Intelligence")

        st.text_area(
            "Search results",
            search_result,
            height=450,
            disabled=True
        )

    with tab3:

        st.markdown("### Website Content Extraction")

        st.text_area(
            "Extracted content",
            scraped_content,
            height=450,
            disabled=True
        )

    with tab4:

        st.markdown("### Quality Assessment")

        st.markdown(feedback)

        st.download_button(
            "⬇️ Export Critic Review",
            data=feedback,
            file_name=f"{safe_slug}_review.txt",
            mime="text/plain"
        )


# =========================================================
# EMPTY STATE
# =========================================================

else:

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">From question to conclusion</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-caption">An intelligent workflow designed to automate the research lifecycle.</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Your research reports will appear here after you run your first task."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    ◈ NEXORA AI &nbsp; • &nbsp; RESEARCH INTELLIGENCE PLATFORM
    <br><br>
    BUILT WITH STREAMLIT · LANGCHAIN · LANGGRAPH · GROQ · TAVILY
</div>
""", unsafe_allow_html=True)


if __name__ == "__main__":
    pass
