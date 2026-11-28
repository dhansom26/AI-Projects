from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END
from app.config import OPENAI_API_KEY,OPENAI_MODEL,MAX_RESEARCH_ROUNDS
from app.search import search_web
from app.state import ResearchState