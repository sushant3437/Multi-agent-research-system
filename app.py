import streamlit as st
import time
from agents import run_search, run_reader, writer_chain, critic_chain

st.set_page_config(
    page_title="ResearchMind · AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist+Mono:wght@300;400;500&family=Geist:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Geist', sans-serif; }
.stApp { background: #F4F1EC; }
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 4rem !important;
    padding-left: 3rem !important;
    padding-right: 3rem !important;
    max-width: 1140px !important;
}

.rm-logo {
    font-family: 'Instrument Serif', serif;
    font-size: 2.8rem; font-weight: 400;
    color: #1a1a1a; letter-spacing: -0.02em; line-height: 1.1; margin: 0;
}
.rm-logo em { font-style: italic; color: #C85C2D; }
.rm-tagline {
    font-family: 'Geist Mono', monospace; font-size: 0.65rem;
    color: #999; letter-spacing: 0.2em; text-transform: uppercase; margin-top: 0.25rem;
}
.rm-header-rule { height: 2px; background: #1a1a1a; margin: 1.2rem 0 2rem; }

.stTextInput > div > div > input {
    background: #ffffff !important; border: 2px solid #1a1a1a !important;
    border-radius: 8px !important; color: #1a1a1a !important;
    caret-color: #C85C2D !important; font-family: 'Geist', sans-serif !important;
    font-size: 1.05rem !important; padding: 0.9rem 1.2rem !important;
    box-shadow: 4px 4px 0 #1a1a1a !important;
}
.stTextInput > div > div > input:focus {
    border-color: #C85C2D !important; box-shadow: 4px 4px 0 #C85C2D !important;
}
.stTextInput > div > div > input::placeholder { color: #bbb !important; }
.stTextInput > label {
    font-family: 'Geist Mono', monospace !important; font-size: 0.7rem !important;
    letter-spacing: 0.18em !important; text-transform: uppercase !important;
    color: #666 !important; font-weight: 500 !important;
}

.stButton > button {
    background: #1a1a1a !important; color: #F4F1EC !important;
    font-family: 'Geist', sans-serif !important; font-weight: 500 !important;
    font-size: 1rem !important; border: 2px solid #1a1a1a !important;
    border-radius: 8px !important; padding: 0.75rem 1.5rem !important;
    box-shadow: 4px 4px 0 #C85C2D !important;
    transition: box-shadow 0.1s, transform 0.1s !important; width: 100% !important;
    margin-top: 0.5rem !important;
}
.stButton > button:hover {
    box-shadow: 6px 6px 0 #C85C2D !important; transform: translate(-1px,-1px) !important;
}
.stButton > button:active {
    box-shadow: 2px 2px 0 #C85C2D !important; transform: translate(2px,2px) !important;
}

.rm-chips {
    display: flex; gap: 0.5rem; flex-wrap: wrap;
    align-items: center; margin-top: 0.8rem;
}
.rm-chip-label {
    font-family: 'Geist Mono', monospace; font-size: 0.63rem;
    color: #aaa; letter-spacing: 0.15em; text-transform: uppercase;
}
.rm-chip {
    background: #fff; border: 1.5px solid #ccc; border-radius: 5px;
    padding: 0.22rem 0.65rem; font-family: 'Geist', sans-serif;
    font-size: 0.78rem; color: #555;
}

/* ── PIPELINE ── */
.rm-pipeline {
    background: #1a1a1a; border-radius: 12px; padding: 1.4rem 1.4rem 0.8rem;
}
.rm-pipeline-title {
    font-family: 'Geist Mono', monospace; font-size: 0.62rem;
    letter-spacing: 0.22em; text-transform: uppercase; color: #666;
    padding-bottom: 0.9rem; border-bottom: 1px solid #2e2e2e; margin-bottom: 0.5rem;
}
.rm-step {
    display: flex; align-items: flex-start; gap: 0.85rem;
    padding: 0.85rem 0; border-bottom: 1px solid #252525;
}
.rm-step:last-child { border-bottom: none; }
.rm-step-icon {
    width: 30px; height: 30px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Geist Mono', monospace; font-size: 0.7rem; font-weight: 500;
    flex-shrink: 0; margin-top: 2px;
}
.icon-waiting { background:#242424; color:#444; border:1.5px solid #333; }
.icon-running { background:#C85C2D; color:#fff; border:1.5px solid #C85C2D; animation: pulse 1.3s ease-out infinite; }
.icon-done    { background:#1a3d2a; color:#52b788; border:1.5px solid #2d6a4f; }

@keyframes pulse {
    0%   { box-shadow: 0 0 0 0 rgba(200,92,45,0.6); }
    70%  { box-shadow: 0 0 0 7px rgba(200,92,45,0); }
    100% { box-shadow: 0 0 0 0 rgba(200,92,45,0); }
}

.rm-step-name { font-family:'Geist',sans-serif; font-size:0.86rem; font-weight:500; }
.name-waiting { color:#444; }
.name-running { color:#f0ebe0; }
.name-done    { color:#d0cfc8; }
.rm-step-desc { font-family:'Geist',sans-serif; font-size:0.74rem; margin-top:0.1rem; }
.desc-waiting { color:#555; }
.desc-running { color:#C85C2D; }
.desc-done    { color:#3d3d3a; }
.rm-step-status { font-family:'Geist Mono',monospace; font-size:0.6rem; letter-spacing:0.1em; text-transform:uppercase; margin-top:0.2rem; }
.status-waiting { color:#3a3a3a; }
.status-running { color:#C85C2D; }
.status-done    { color:#52b788; }

.rm-divider { height: 2px; background: #1a1a1a; margin: 2.5rem 0; }
.rm-results-heading {
    font-family: 'Instrument Serif', serif; font-size: 2rem; font-weight: 400;
    color: #1a1a1a; letter-spacing: -0.02em; margin-bottom: 1.2rem;
}

[data-testid="stExpander"] {
    background: #fff !important; border: 1.5px solid #d5d0c8 !important;
    border-radius: 8px !important; margin-bottom: 0.8rem !important; overflow: hidden !important;
}
.rm-raw {
    font-family: 'Geist Mono', monospace; font-size: 0.76rem; color: #444;
    line-height: 1.7; white-space: pre-wrap; padding: 1rem 1.2rem;
    background: #fff; max-height: 280px; overflow-y: auto;
}

.rm-report-wrap {
    background: #fff; border: 2px solid #1a1a1a; border-radius: 10px;
    box-shadow: 5px 5px 0 #1a1a1a; overflow: hidden; margin-bottom: 1.2rem;
}
.rm-report-header {
    background: #1a1a1a; padding: 0.75rem 1.4rem;
    display: flex; align-items: center; gap: 0.6rem;
}
.rm-report-dot { width:8px; height:8px; border-radius:50%; background:#C85C2D; }
.rm-report-label {
    font-family: 'Geist Mono', monospace; font-size: 0.65rem;
    letter-spacing: 0.2em; text-transform: uppercase; color: #d0cdc6;
}
.rm-report-body { padding: 2rem 2.2rem; }
.rm-report-body p, .rm-report-body li { color: #333 !important; font-size:0.95rem !important; line-height:1.8 !important; }
.rm-report-body h1, .rm-report-body h2, .rm-report-body h3 {
    font-family:'Instrument Serif',serif !important; font-weight:400 !important; color:#1a1a1a !important;
}
.rm-report-body h2 { border-bottom:1.5px solid #e5e0d5; padding-bottom:0.4rem; margin-top:1.8rem; }
.rm-report-body a { color:#C85C2D !important; }
.rm-report-body strong { color:#1a1a1a !important; font-weight:600 !important; }

.rm-critic-wrap {
    background: #f0faf5; border: 2px solid #2d6a4f; border-radius: 10px;
    box-shadow: 5px 5px 0 #2d6a4f; overflow: hidden; margin-top: 1.2rem;
}
.rm-critic-header {
    background: #2d6a4f; padding: 0.75rem 1.4rem;
    display: flex; align-items: center; gap: 0.6rem;
}
.rm-critic-label {
    font-family: 'Geist Mono', monospace; font-size: 0.65rem;
    letter-spacing: 0.2em; text-transform: uppercase; color: #b7e4c7;
}
.rm-critic-body { padding: 1.8rem 2.2rem; }
.rm-critic-body p, .rm-critic-body li { color:#1a3a28 !important; font-size:0.93rem !important; line-height:1.8 !important; }
.rm-critic-body h1, .rm-critic-body h2, .rm-critic-body h3 {
    font-family:'Instrument Serif',serif !important; font-weight:400 !important; color:#1a3a28 !important;
}
.rm-critic-body strong { color:#1a3a28 !important; font-weight:600 !important; }

.stDownloadButton > button {
    background: #fff !important; color: #1a1a1a !important;
    font-family: 'Geist', sans-serif !important; font-size: 0.85rem !important;
    font-weight: 500 !important; border: 1.5px solid #1a1a1a !important;
    border-radius: 6px !important; padding: 0.55rem 1.1rem !important;
    box-shadow: 3px 3px 0 #1a1a1a !important;
}
.stDownloadButton > button:hover {
    box-shadow: 3px 3px 0 #C85C2D !important; border-color: #C85C2D !important; color: #C85C2D !important;
}

.stSpinner > div { color: #C85C2D !important; }

.rm-progress-bar-bg {
    background: #e5e0d5; border-radius: 4px; height: 6px;
    margin: 1rem 0 0.5rem; overflow: hidden;
}
.rm-progress-bar-fill {
    height: 100%; background: #C85C2D; border-radius: 4px;
    transition: width 0.4s ease;
}
.rm-progress-label {
    font-family: 'Geist Mono', monospace; font-size: 0.68rem;
    color: #C85C2D; letter-spacing: 0.1em;
}

.rm-footer {
    font-family: 'Geist Mono', monospace; font-size: 0.63rem; color: #bbb;
    text-align: center; margin-top: 4rem; letter-spacing: 0.14em;
    text-transform: uppercase; border-top: 1.5px solid #d5d0c8; padding-top: 1.5rem;
}
</style>
""", unsafe_allow_html=True)


# ── Session state ─────────────────────────────────────────────────────────────
defaults = {
    "results": {},
    "current_step": None,   # "search" | "reader" | "writer" | "critic" | "done"
    "running": False,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Helpers ───────────────────────────────────────────────────────────────────
STEPS = ["search", "reader", "writer", "critic"]

def get_state(step):
    r = st.session_state.results
    if step in r:
        return "done"
    if st.session_state.current_step == step:
        return "running"
    return "waiting"

def render_step(num, title, desc, state):
    icons    = {"waiting": num, "running": "●", "done": "✓"}
    statuses = {"waiting": "Waiting", "running": "Running…", "done": "Complete"}
    st.markdown(f"""
    <div class="rm-step">
        <div class="rm-step-icon icon-{state}">{icons[state]}</div>
        <div style="flex:1">
            <div class="rm-step-name name-{state}">{title}</div>
            <div class="rm-step-desc desc-{state}">{desc}</div>
            <div class="rm-step-status status-{state}">{statuses[state]}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def progress_pct():
    done = len(st.session_state.results)
    running = 1 if st.session_state.current_step and st.session_state.current_step != "done" else 0
    return int(((done + running * 0.5) / 4) * 100)


# ── HEADER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex;justify-content:space-between;align-items:flex-end;padding-bottom:0.2rem;">
    <div>
        <div class="rm-logo">Research<em>Mind</em></div>
        <div class="rm-tagline">Multi-agent AI research system</div>
    </div>
    <div style="font-family:'Geist Mono',monospace;font-size:0.63rem;letter-spacing:0.2em;
                text-transform:uppercase;background:#1a1a1a;color:#F4F1EC;
                padding:0.35rem 0.85rem;border-radius:5px;">
        4-Agent Pipeline
    </div>
</div>
<div class="rm-header-rule"></div>
""", unsafe_allow_html=True)


# ── MAIN LAYOUT ───────────────────────────────────────────────────────────────
col_main, col_pipe = st.columns([2.6, 1], gap="large")

with col_main:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g.  India's 2011 Cricket World Cup win",
        key="topic_input",
    )
    run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
    st.markdown("""
    <div class="rm-chips">
        <span class="rm-chip-label">Try →</span>
        <span class="rm-chip">LLM agents 2025</span>
        <span class="rm-chip">CRISPR gene editing</span>
        <span class="rm-chip">Fusion energy progress</span>
    </div>
    """, unsafe_allow_html=True)

    # Progress bar shown while running
    if st.session_state.running or st.session_state.current_step == "done":
        pct = progress_pct()
        step_names = {
            "search": "Searching the web…",
            "reader": "Scraping sources…",
            "writer": "Writing report…",
            "critic": "Critiquing report…",
            "done":   "Pipeline complete ✓",
        }
        label = step_names.get(st.session_state.current_step, "")
        st.markdown(f"""
        <div style="margin-top:1.2rem;">
            <div class="rm-progress-label">{label}</div>
            <div class="rm-progress-bar-bg">
                <div class="rm-progress-bar-fill" style="width:{pct}%"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

with col_pipe:
    st.markdown('<div class="rm-pipeline"><div class="rm-pipeline-title">Pipeline Status</div>', unsafe_allow_html=True)
    render_step("01", "Search Agent",  "Gathers web info",    get_state("search"))
    render_step("02", "Reader Agent",  "Scrapes top sources", get_state("reader"))
    render_step("03", "Writer Chain",  "Drafts the report",   get_state("writer"))
    render_step("04", "Critic Chain",  "Reviews & scores",    get_state("critic"))
    st.markdown("</div>", unsafe_allow_html=True)


# ── TRIGGER ───────────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.current_step = "search"
        st.rerun()


# ── STEP-BY-STEP EXECUTION (one step per rerun) ───────────────────────────────
if st.session_state.running:
    step = st.session_state.current_step
    topic_val = st.session_state.topic_input
    r = st.session_state.results

    if step == "search":
        with st.spinner("🔍  Search Agent is gathering information…"):
            r["search"] = run_search(topic_val)
        st.session_state.results = r
        st.session_state.current_step = "reader"
        st.rerun()

    elif step == "reader":
        with st.spinner("📄  Reader Agent is scraping sources…"):
            r["reader"] = run_reader(r["search"])
        st.session_state.results = r
        st.session_state.current_step = "writer"
        st.rerun()

    elif step == "writer":
        with st.spinner("✍️  Writer is drafting the report…"):
            r["writer"] = writer_chain.invoke({
                "topic": topic_val,
                "research": f"SEARCH RESULTS:\n{r['search']}\n\nSCRAPED CONTENT:\n{r['reader']}",
            })
        st.session_state.results = r
        st.session_state.current_step = "critic"
        st.rerun()

    elif step == "critic":
        with st.spinner("🧐  Critic is reviewing the report…"):
            r["critic"] = critic_chain.invoke({"report": r["writer"]})
        st.session_state.results = r
        st.session_state.current_step = "done"
        st.session_state.running = False
        st.rerun()


# ── RESULTS ───────────────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="rm-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="rm-results-heading">Research Output</div>', unsafe_allow_html=True)

    if "search" in r:
        with st.expander("🔍  Search Results (raw)"):
            st.markdown(f'<div class="rm-raw">{r["search"]}</div>', unsafe_allow_html=True)

    if "reader" in r:
        with st.expander("📄  Scraped Content (raw)"):
            st.markdown(f'<div class="rm-raw">{r["reader"]}</div>', unsafe_allow_html=True)

    if "writer" in r:
        import markdown as md_lib
        try:
            report_html = md_lib.markdown(r["writer"], extensions=["extra", "nl2br"])
        except Exception:
            report_html = r["writer"].replace("\n", "<br>")

        st.markdown(f"""
        <div class="rm-report-wrap">
            <div class="rm-report-header">
                <div class="rm-report-dot"></div>
                <span class="rm-report-label">Final Research Report</span>
            </div>
            <div class="rm-report-body">{report_html}</div>
        </div>
        """, unsafe_allow_html=True)

        st.download_button(
            label="⬇  Download Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    if "critic" in r:
        try:
            critic_html = md_lib.markdown(r["critic"], extensions=["extra", "nl2br"])
        except Exception:
            critic_html = r["critic"].replace("\n", "<br>")

        st.markdown(f"""
        <div class="rm-critic-wrap">
            <div class="rm-critic-header">
                <span class="rm-critic-label">🧐  Critic Feedback</span>
            </div>
            <div class="rm-critic-body">{critic_html}</div>
        </div>
        """, unsafe_allow_html=True)


# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="rm-footer">ResearchMind · Powered by LangChain · Built with Streamlit</div>
""", unsafe_allow_html=True)