from langchain_core.tools import tool
from duckduckgo_search import DDGS
from typing import List
import httpx
from bs4 import BeautifulSoup


@tool
def web_search(query: str, max_results: int = 5) -> List[dict]:
    """Search the web using DuckDuckGo. Returns list of results with title, url, snippet."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return [{"title": r.get("title", ""), "url": r.get("href", ""), "snippet": r.get("body", "")} for r in results]
    except Exception as e:
        return [{"error": str(e)}]


@tool
def fetch_url(url: str, extract_text: bool = True) -> dict:
    """Fetch the content of a URL. Returns text content and metadata."""
    try:
        headers = {"User-Agent": "ROSE-AI-Assistant/0.1 (research assistant)"}
        response = httpx.get(url, headers=headers, follow_redirects=True, timeout=15)
        response.raise_for_status()

        if extract_text:
            soup = BeautifulSoup(response.text, "html.parser")
            # Remove script and style tags
            for tag in soup(["script", "style", "nav", "header", "footer"]):
                tag.decompose()
            text = soup.get_text(separator="\n", strip=True)
            # Trim to reasonable length
            text = text[:8000] if len(text) > 8000 else text
            return {"url": url, "content": text, "status": response.status_code}

        return {"url": url, "content": response.text[:8000], "status": response.status_code}
    except Exception as e:
        return {"url": url, "error": str(e)}
