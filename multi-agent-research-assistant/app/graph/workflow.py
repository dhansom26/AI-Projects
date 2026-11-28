# This is the main LangGraph workflow.
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from app.graph.state import ResearchState

from app.graph.nodes import (
    research_node,
    competitor_node,
    validation_node,
    report_node
)

from app.agents.supervisor import (
    choose_next_step
)


def build_research_graph():

    graph = StateGraph(ResearchState)

    # Register nodes

    graph.add_node(
        "research",
        research_node
    )

    graph.add_node(
        "competitor_analysis",
        competitor_node
    )

    graph.add_node(
        "validation",
        validation_node
    )

    graph.add_node(
        "report",
        report_node
    )

    # Initial execution

    graph.add_edge(
        START,
        "research"
    )

    graph.add_edge(
        "research",
        "competitor_analysis"
    )

    graph.add_edge(
        "competitor_analysis",
        "validation"
    )

    # Supervisor-based conditional routing

    graph.add_conditional_edges(
        "validation",
        choose_next_step,
        {
            "research": "research",
            "report": "report"
        }
    )

    graph.add_edge(
        "report",
        END
    )

    return graph.compile()


research_graph = build_research_graph()


def run_research(
    topic: str,
    competitors: list[str] | None = None
):

    if not topic.strip():

        raise ValueError(
            "Research topic cannot be empty."
        )

    initial_state: ResearchState = {

        "topic": topic.strip(),

        "competitors": competitors or [],

        "research_results": [],

        "competitor_results": [],

        "gaps": [],

        "research_round": 0
    }

    result = research_graph.invoke(
        initial_state
    )

    return {

        "topic": topic,

        "report": result.get(
            "report", ""
        ),

        "sources": result.get(
            "sources", []
        ),

        "validation": result.get(
            "validation", ""
        ),

        "research_rounds": result.get(
            "research_round", 0
        )
    }