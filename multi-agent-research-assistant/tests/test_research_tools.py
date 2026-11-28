from app.tools.research_tools import (
    build_competitor_queries
)


def test_builds_competitor_queries():

    queries = build_competitor_queries(
        ["Temenos", "FIS"]
    )

    assert len(queries) == 2

    assert "Temenos" in queries[0]