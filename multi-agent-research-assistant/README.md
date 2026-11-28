# Multi-Agent Research Assistant

A modular research assistant built using:

- Python
- LangGraph
- OpenAI
- Tavily
- FastAPI
- Streamlit

## Workflow

START
  |
Research Agent
  |
Competitor Agent
  |
Validation Agent
  |
Supervisor
  |
  +---- Insufficient ----> Research Agent
  |
  +---- Sufficient ------> Report Agent
  |
 END

## Setup

py -3.11 -m venv .venv

.venv\Scripts\activate.bat

python -m pip install --upgrade pip

pip install -r requirements.txt

copy .env.example .env

Configure OpenAI and Tavily API keys in .env.

## Run API

uvicorn app.main:app --reload

API documentation:
http://localhost:8000/docs

## Run UI

streamlit run app/ui/streamlit_app.py

## Run Tests

pytest -q
#Tavily
https://app.tavily.com/home for APIKEY generation
"# AICode" 
