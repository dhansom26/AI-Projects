import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

MAX_RESEARCH_ROUNDS = max(
    1,
    int(os.getenv("MAX_RESEARCH_ROUNDS", "2"))
)

SEARCH_RESULTS_PER_QUERY = max(
    1,
    int(os.getenv("SEARCH_RESULTS_PER_QUERY", "5"))
)
