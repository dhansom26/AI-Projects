from functools import lru_cache
from langchain_chroma import Chroma#Do not use import langchain-chroma. Hyphens are not valid in Python import names.
from langchain_openai import OpenAIEmbeddings
from app.config import (
    OPENAI_API_KEY,EMBEDDING_MODEL,CHROMA_DIR, COLLECTION_NAME
)


def _l2_distance_to_relevance(distance: float) -> float:
    """Convert Chroma's squared L2 distance to cosine relevance for unit vectors.

    OpenAI embeddings are unit-normalized, so squared L2 distance d maps to
    cosine similarity as 1 - d / 2. LangChain's default L2 conversion assumes
    an unsquared Euclidean distance and can produce misleading negative scores.
    """
    return max(0.0, min(1.0, 1.0 - float(distance) / 2.0))


@lru_cache(maxsize=1) # to ensure that the vector store is initialized only once and reused across multiple calls, improving performance and reducing redundant initializations.
def get_vector_store() -> Chroma:
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is not set. Add it in.env file.")
    embeddings=OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        api_key=OPENAI_API_KEY,
    )
    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings,
        relevance_score_fn=_l2_distance_to_relevance,#Chroma’s squared L2 distances to cosine relevance for OpenAI’s normalized embeddings.
    )
#Chroma collection uses L2 distance, but LangChain’s default conversion treats that distance as unsquared. That produced misleading near-zero and negative “relevance” scores. The 0.25 threshold then rejected the best chunks, so the graph skipped answer generation.
# import threading
# above import statement is perfectly fine in between the code as well as inside functions in Python sometimes for lazy loading
# _vector_store = None
# _vector_store_lock = threading.Lock()

# def initialize_vector_store():

#     embeddings = OpenAIEmbeddings(
#         model="text-embedding-3-small"
#     )

#     vector_store = Chroma(
#         collection_name="banking_documents",
#         embedding_function=embeddings,
#         persist_directory="./chroma_db"
#     )

#     return vector_store


#Use of global variable
# Python naming	Meaning	Java equivalent (approx.)
# name	Public	public
# _name	Internal / protected by convention	protected
# __name	Name-mangled	private-like
# __name__	Special Python method/name	No direct equivalent

#Varibale scope in Python
# Scope	Description
# Local	Defined inside a function
# Enclosing	Defined in an outer function
# Global	Defined at module level
# Built-in	Python's predefined names, such as print() and len()
# This is commonly called the LEGB scope resolution rule.




# def get_vector_store():
#     global _vector_store

#     if _vector_store is None:
#         with _vector_store_lock: #with _vector_store_lock: add this if vector store lock is implemented for thread safety
#             if _vector_store is None:
#                 _vector_store = initialize_vector_store()

#     return _vector_store

def add_documents(chunks):
    if not chunks:
        return 0
    
    ids=get_vector_store().add_documents(chunks)
    return len(ids)

def search_documents(question:str,k:int=5):
    if not question:
        return []
    results=get_vector_store().similarity_search_with_relevance_scores(question,k=k)
    return results
