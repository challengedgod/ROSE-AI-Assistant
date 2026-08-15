"""Research subsystem: literature search, data analysis, and citation
management used by ROSE's Research and Science agents."""

from rose.research.literature import search_literature, rank_by_relevance
from rose.research.analysis import summarize_dataframe, linear_regression, descriptive_stats
from rose.research.citations import Citation, CitationManager

__all__ = [
    "search_literature",
    "rank_by_relevance",
    "summarize_dataframe",
    "linear_regression",
    "descriptive_stats",
    "Citation",
    "CitationManager",
]
