from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
import re

llm = ChatOllama(model="mistral", temperature=0)


# ── Search step ───────────────────────────────────────────────────────────────
def run_search(topic: str) -> str:
    """Run a web search and return results as a plain string."""
    results = web_search.invoke({"query": topic})
    if isinstance(results, list):
        return "\n".join(str(r) for r in results)
    return str(results)


# ── Reader step ───────────────────────────────────────────────────────────────
def run_reader(search_results: str) -> str:
    """Extract URLs from search results and scrape the top 3 for content."""
    urls = re.findall(r'https?://[^\s\'"<>]+', search_results)
    if not urls:
        return "No URLs found in search results to scrape."

    content = []
    for url in urls[:3]:
        try:
            scraped = scrape_url.invoke({"url": url})
            if scraped and scraped.strip():
                content.append(f"Source: {url}\n\n{scraped.strip()}")
        except Exception as e:
            content.append(f"Source: {url}\n\n[Failed to scrape: {e}]")

    return "\n\n---\n\n".join(content) if content else "No content could be scraped."


# ── Writer chain ──────────────────────────────────────────────────────────────
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, well-structured, "
               "factual reports based on provided research material."),
    ("human", """Write a detailed research report on the following topic.

Topic: {topic}

Research Material:
{research}

Your report must include:
- **Introduction** — overview of the topic
- **Key Findings** — the most important insights from the research
- **Analysis** — deeper discussion of trends, implications, or context
- **Conclusion** — summary and takeaways
- **Sources** — list any URLs or references found in the research material

Use markdown formatting. Be thorough but concise.
"""),
])

writer_chain = writer_prompt | llm | StrOutputParser()


# ── Critic chain ──────────────────────────────────────────────────────────────
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a rigorous academic critic. Evaluate research reports "
               "honestly and constructively."),
    ("human", """Evaluate the following research report carefully.

Report:
{report}

Provide your evaluation with these sections:
- **Score** — a rating out of 10 with brief justification
- **Strengths** — what the report does well
- **Weaknesses / Areas for Improvement** — specific gaps or issues
- **Verdict** — one sentence summary of overall quality
"""),
])

critic_chain = critic_prompt | llm | StrOutputParser()