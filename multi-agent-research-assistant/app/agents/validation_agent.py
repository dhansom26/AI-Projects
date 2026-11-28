from app.llm.model_factory import get_chat_model

from app.prompts.loader import load_prompt

#This agent checks whether the research gathered is sufficient.
# It uses the LLM to identify gaps and source-quality concerns.

def run_validation_agent(state: dict) -> dict:

    evidence = (
        state.get("research_results", [])
        + state.get("competitor_results", [])
    )[-35:]

    prompt = load_prompt(
        "validation.txt"
    ).format(
        topic=state["topic"],
        evidence=evidence
    )

    response = get_chat_model().invoke(
        prompt
    )

    validation = str(response.content)

    gaps = []

    if "INSUFFICIENT" in validation.upper():

        for line in validation.splitlines():

            clean = line.strip("- •* ").strip()

            if clean and any(
                word in clean.lower()
                for word in (
                    "gap",
                    "missing",
                    "need",
                    "limited",
                    "lack"
                )
            ):
                gaps.append(clean)

        gaps = gaps[:3]

        if not gaps:

            gaps = [
                "Gather additional independent sources."
            ]

    return {
        "validation": validation,
        "gaps": gaps
    }