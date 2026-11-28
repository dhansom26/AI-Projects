from app.tools.research_tools import (
    build_competitor_queries
)

from app.tools.web_search import search_web


def run_competitor_agent(state: dict) -> dict:

    competitors = state.get(
        "competitors", []
    )

    all_results = []

    queries = build_competitor_queries(
        competitors
    )

    for query in queries:

        results = search_web(query)

        all_results.extend(results)

    return {
        "competitor_results": all_results
    }