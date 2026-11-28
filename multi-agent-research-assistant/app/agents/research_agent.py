#Responsible for gathering general information about the research topic.
from app.tools.web_search import search_web


def run_research_agent(state: dict) -> dict:

    topic = state["topic"]

    gaps = state.get("gaps", [])

    query = topic

    if gaps:

        query += (
            " Additional evidence needed: "
            + "; ".join(gaps)
        )

    results = search_web(query)

    previous_results = state.get(
        "research_results", []
    )

    return {
        "research_results": (
            previous_results + results
        ),

        "research_round": (
            state.get("research_round", 0) + 1
        )
    }