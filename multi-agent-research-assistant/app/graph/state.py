from typing import TypedDict, Any


class ResearchState(TypedDict, total=False): #total=False? allows fields to be optional when a state is initially created or updated by different nodes. For example, report does not exist until the Report Agent execute

    topic: str

    competitors: list[str]

    research_results: list[dict[str, Any]]

    competitor_results: list[dict[str, Any]]

    validation: str

    gaps: list[str]

    research_round: int

    report: str

    sources: list[dict[str, str]]