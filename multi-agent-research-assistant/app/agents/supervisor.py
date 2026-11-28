# The Supervisor decides whether to repeat research or proceed to report generation.
# Supervisor does not perform research itself. It only controls workflow routing.
from app.config import MAX_RESEARCH_ROUNDS


def choose_next_step(state: dict) -> str:

    gaps = state.get("gaps", [])

    research_round = state.get(
        "research_round", 0
    )

    if (
        gaps
        and research_round < MAX_RESEARCH_ROUNDS
    ):

        return "research"

    return "report"