"""The common shape every firm's postings get converted into."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    id: str          # unique within the firm, e.g. Greenhouse job id
    firm: str        # e.g. "Jane Street"
    title: str
    location: str    # as the firm writes it, e.g. "New York, New York, United States"
    url: str
    description: str  # plain text, HTML stripped
