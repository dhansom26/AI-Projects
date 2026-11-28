from app.agents.supervisor import (
    choose_next_step
)


def test_routes_to_report_when_no_gaps():

    state = {
        "gaps": [],
        "research_round": 1
    }

    assert (
        choose_next_step(state)
        == "report"
    )


def test_retries_when_gaps_exist():

    state = {
        "gaps": ["Need more evidence"],
        "research_round": 1
    }

    assert (
        choose_next_step(state)
        == "research"
    )