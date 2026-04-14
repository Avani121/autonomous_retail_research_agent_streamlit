from crewai.tools import tool
from ddgs import DDGS

@tool("Internet Search Tool")
def search_tool(query: str) -> str:
    """Search internet for information."""

    results = []

    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append(r["body"])

    return "\n".join(results)
