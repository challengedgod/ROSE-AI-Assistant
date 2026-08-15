from langchain_core.tools import tool
import httpx
import arxiv
from typing import List, Optional


@tool
def search_arxiv(query: str, max_results: int = 5, category: Optional[str] = None) -> List[dict]:
    """Search arXiv for scientific papers. Returns papers with title, authors, abstract, URL."""
    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance,
        )
        results = []
        for paper in search.results():
            results.append({
                "title": paper.title,
                "authors": [a.name for a in paper.authors],
                "abstract": paper.summary[:500],
                "url": paper.entry_id,
                "pdf_url": paper.pdf_url,
                "published": str(paper.published.date()),
                "categories": paper.categories,
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]


@tool
def search_semantic_scholar(query: str, max_results: int = 5) -> List[dict]:
    """Search Semantic Scholar for academic papers. Returns papers with title, abstract, citations."""
    try:
        url = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {
            "query": query,
            "limit": max_results,
            "fields": "title,abstract,authors,year,citationCount,url,externalIds",
        }
        response = httpx.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        results = []
        for paper in data.get("data", []):
            results.append({
                "title": paper.get("title", ""),
                "authors": [a.get("name", "") for a in paper.get("authors", [])],
                "abstract": (paper.get("abstract") or "")[:500],
                "year": paper.get("year"),
                "citations": paper.get("citationCount", 0),
                "url": paper.get("url", ""),
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]


@tool
def search_pubmed(query: str, max_results: int = 5) -> List[dict]:
    """Search PubMed for biomedical literature. Returns papers with title, PMID, and summary."""
    try:
        esearch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        esearch_params = {
            "db": "pubmed",
            "term": query,
            "retmax": max_results,
            "retmode": "json",
        }
        esearch_resp = httpx.get(esearch_url, params=esearch_params, timeout=15)
        esearch_resp.raise_for_status()
        id_list = esearch_resp.json().get("esearchresult", {}).get("idlist", [])

        if not id_list:
            return []

        esummary_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
        esummary_params = {
            "db": "pubmed",
            "id": ",".join(id_list),
            "retmode": "json",
        }
        esummary_resp = httpx.get(esummary_url, params=esummary_params, timeout=15)
        esummary_resp.raise_for_status()
        summary_data = esummary_resp.json().get("result", {})

        results = []
        for pmid in id_list:
            item = summary_data.get(pmid, {})
            if not item:
                continue
            results.append({
                "pmid": pmid,
                "title": item.get("title", ""),
                "authors": [a.get("name", "") for a in item.get("authors", [])],
                "journal": item.get("fulljournalname", ""),
                "pub_date": item.get("pubdate", ""),
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            })
        return results
    except Exception as e:
        return [{"error": str(e)}]


@tool
def fetch_arxiv_paper(arxiv_id: str) -> dict:
    """Fetch full details of an arXiv paper by its ID (e.g. '2301.01234')."""
    try:
        search = arxiv.Search(id_list=[arxiv_id])
        paper = next(search.results())
        return {
            "title": paper.title,
            "authors": [a.name for a in paper.authors],
            "abstract": paper.summary,
            "url": paper.entry_id,
            "pdf_url": paper.pdf_url,
            "published": str(paper.published.date()),
            "updated": str(paper.updated.date()),
            "categories": paper.categories,
            "comment": paper.comment,
        }
    except Exception as e:
        return {"error": str(e)}
