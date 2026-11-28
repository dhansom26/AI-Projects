import requests
from app.config import(
    TAVILY_API_KEY,
    SEARCH_RESULTS_PER_QUERY
)

TAVILY_ENDPOINT = "https://api.tavily.com/search"

def search_web(query:str) ->list[dict]:
    if not TAVILY_API_KEY:
        raise RuntimeError(
            "TAVILY_API_KEY is missing."
        )

    response=requests.post(
        TAVILY_ENDPOINT,
        json={
            "api_key":TAVILY_API_KEY,
            "query":query,
            "search_depth":"basic",
            "max_results":SEARCH_RESULTS_PER_QUERY,
            "include_answer":False
        },
        timeout=45
    )
    response.raise_for_status()
    payload=response.json()
    results=[]

    for item in payload.get("results",[]):

        results.append({
            "title":item.get("title",""),
            "url":item.get("url",""),
            "content":item.get("content","")
        })

    return results    