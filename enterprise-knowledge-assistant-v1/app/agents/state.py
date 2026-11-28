from typing import TypedDict,Any
class RAGState(TypedDict,total=False):
    question:str
    retrieved_docs:list[Any]
    relevance_scores:list[float]
    context:str
    is_relevant:bool
    answer:str
    citations:list[dict]