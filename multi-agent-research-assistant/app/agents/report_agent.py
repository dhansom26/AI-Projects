from app.llm.model_factory import get_chat_model

from app.prompts.loader import load_prompt

#Generates the final report and prepares a source index.
def run_report_agent(state: dict) -> dict:

    research = state.get(
        "research_results", []
    )

    competitor = state.get(
        "competitor_results", []
    )

    evidence = research + competitor

    sources = []

    seen_urls = set()

    for item in evidence:

        url = item.get("url", "")

        if url and url not in seen_urls:

            seen_urls.add(url)

            sources.append({
                "id": f"S{len(sources) + 1}",
                "title": item.get("title", ""),
                "url": url
            })

    prompt = load_prompt(
        "report.txt"
    ).format(
        topic=state["topic"],
        competitors=state.get("competitors", []),
        research_evidence=research,
        competitor_evidence=competitor,
        validation=state.get("validation", ""),
        sources=sources
    )

    response = get_chat_model().invoke(
        prompt
    )

    report = str(response.content)

    source_index = "\n".join(
        f'[{source["id"]}] '
        f'{source["title"]} — {source["url"]}'
        for source in sources
    )

    return {
        "report": (
            report
            + "\n\n## Source index\n"
            + source_index
        ),

        "sources": sources
    }