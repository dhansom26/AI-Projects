from app.agents.research_agent import (
    run_research_agent
)

from app.agents.competitor_agent import (
    run_competitor_agent
)

from app.agents.validation_agent import (
    run_validation_agent
)

from app.agents.report_agent import (
    run_report_agent
)


def research_node(state):

    return run_research_agent(state)


def competitor_node(state):

    return run_competitor_agent(state)


def validation_node(state):

    return run_validation_agent(state)


def report_node(state):

    return run_report_agent(state)