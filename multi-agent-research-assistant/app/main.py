import logging

from fastapi import FastAPI, HTTPException

from pydantic import BaseModel, Field

from app.graph.workflow import run_research


app = FastAPI(
    title="Multi-Agent Research Assistant",
    description=(
        "LangGraph-based research "
        "and competitor analysis"
    ),
    version="1.0.0"
)

logger = logging.getLogger(__name__)


class ResearchRequest(BaseModel):

    topic: str = Field(
        min_length=5,
        max_length=500
    )

    competitors: list[str] = Field(
        default_factory=list,
        max_length=10
    )


@app.get("/health")
def health():

    return {
        "status": "ok"
    }


@app.post("/research")
def research(request: ResearchRequest):

    try:

        logger.info(
            "Starting research request (competitors=%d)",
            len(request.competitors),
        )

        result = run_research(
            request.topic,
            request.competitors
        )

        logger.info("Research request completed")
        return result

    except Exception as exc:

        logger.exception("Research request failed")

        raise HTTPException(
            status_code=500,
            detail=str(exc)
        )
