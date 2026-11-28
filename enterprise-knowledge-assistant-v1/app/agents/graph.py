from langgraph.graph import StateGraph,START,END
from app.config import RELEVANCE_THRESHOLD
from app.agents.state import RAGState
from app.agents.nodes import retrieve_node, assess_node,generate_node,fallback_node

def build_graph():
    graph=StateGraph(RAGState)
    graph.add_node("retrieve",retrieve_node)
    graph.add_node("assess",assess_node)
    graph.add_node("generate",generate_node)
    graph.add_node("fallback",fallback_node)
    #graph.add_node(END,func=lambda state:{"answer":state.get("answer")})
    
    graph.add_edge(START,"retrieve")
    graph.add_edge("retrieve","assess")
    graph.add_conditional_edges(
        "assess",
        lambda state:"generate" if state["is_relevant"] else "fallback",
        {"generate":"generate","fallback":"fallback"},        
    )
    # instead of conditional edge
    #  graph.add_edge("assess","generate",condition=lambda state:state.get("is_relenvant",False))
    # graph.add_edge("assess","fallback",condition=lambda state:not state.get("is_relenvant",False))
    graph.add_edge("generate",END)
    graph.add_edge("fallback",END)

    return graph.compile()#Where the workflow becomes executable

rag_graph=build_graph()
print(rag_graph.get_graph().draw_mermaid())
print(rag_graph.get_graph().draw_ascii())

def ask_question(question:str) -> dict:
    result=rag_graph.invoke({"question":question})#Where the workflow is executed
    #compile() creates the executable workflow. invoke() starts its execution with the initial state. 
    return {
        "answer":result["answer"],
        "citations": result.get("citations",[]),
        "relevance_scores": result.get("relevance_scores",[]),
        "diagnostics": {
            "retrieved_chunks": len(result.get("retrieved_docs", [])),
            "relevance_scores": result.get("relevance_scores", []),
            "relevance_threshold": RELEVANCE_THRESHOLD,
            "relevant": result.get("is_relevant", False),
            "answer_generated": bool(result.get("is_relevant", False)),
        },

    }
