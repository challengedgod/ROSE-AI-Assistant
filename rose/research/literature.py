"""Literature search and retrieval helpers, aggregating results across
arXiv, Semantic Scholar, and PubMed into a unified format."""

from typing import List, Optional


def search_literature(query: str, max_results: int = 5, sources: Optional[List[str]] = None) -> List[dict]:
    """Search multiple literature sources and merge results.

    `sources` may include any of: "arxiv", "semantic_scholar", "pubmed".
    Defaults to all three.
    """
    from rose.tools.research_apis import search_arxiv, search_semantic_scholar, search_pubmed

    sources = sources or ["arxiv", "semantic_scholar", "pubmed"]
    results: List[dict] = []

    if "arxiv" in sources:
        for r in search_arxiv.invoke({"query": query, "max_results": max_results}):
            r["source_type"] = "arxiv"
            results.append(r)

    if "semantic_scholar" in sources:
        for r in search_semantic_scholar.invoke({"query": query, "max_results": max_results}):
            r["source_type"] = "semantic_scholar"
            results.append(r)

    if "pubmed" in sources:
        for r in search_pubmed.invoke({"query": query, "max_results": max_results}):
            r["source_type"] = "pubmed"
            results.append(r)

    return results


def rank_by_relevance(results: List[dict], query: str) -> List[dict]:
    """Simple relevance ranking: prioritize results whose title/abstract
    contain more query terms, breaking ties by citation count if present."""
    query_terms = set(query.lower().split())

    def score(item: dict) -> tuple:
        text = f"{item.get('title', '')} {item.get('abstract', '')}".lower()
        term_hits = sum(1 for t in query_terms if t in text)
        citations = item.get("citations", 0) or 0
        return (term_hits, citations)

    return sorted(results, key=score, reverse=True)
