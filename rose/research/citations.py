"""Citation management for ROSE's research outputs.

Tracks sources used in a task and formats them into common citation styles.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Citation:
    title: str
    url: Optional[str] = None
    authors: List[str] = field(default_factory=list)
    year: Optional[int] = None
    source_type: str = "web"  # web/arxiv/paper/journal


class CitationManager:
    """Collects citations used during a task and renders them in various
    styles for inclusion in ROSE's final answer."""

    def __init__(self):
        self._citations: List[Citation] = []

    def add(self, citation: Citation) -> None:
        # Avoid duplicate entries for the same URL/title
        for existing in self._citations:
            if citation.url and existing.url == citation.url:
                return
            if not citation.url and existing.title == citation.title:
                return
        self._citations.append(citation)

    def add_from_dict(self, data: dict) -> None:
        self.add(Citation(
            title=data.get("title", "Untitled"),
            url=data.get("url"),
            authors=data.get("authors", []),
            year=data.get("year"),
            source_type=data.get("source_type", "web"),
        ))

    def all(self) -> List[Citation]:
        return list(self._citations)

    def to_plain_list(self) -> List[str]:
        formatted = []
        for c in self._citations:
            authors = ", ".join(c.authors) if c.authors else "Unknown author"
            year = f" ({c.year})" if c.year else ""
            url = f" - {c.url}" if c.url else ""
            formatted.append(f"{authors}{year}. {c.title}{url}")
        return formatted

    def to_apa(self) -> List[str]:
        formatted = []
        for c in self._citations:
            authors = ", ".join(c.authors) if c.authors else "Unknown author"
            year = c.year or "n.d."
            url = f" Retrieved from {c.url}" if c.url else ""
            formatted.append(f"{authors} ({year}). {c.title}.{url}")
        return formatted
