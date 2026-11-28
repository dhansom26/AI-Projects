from langchain_openai import ChatOpenAI

from app.config import OPENAI_API_KEY, OPENAI_MODEL

#Centralized model initialization. All agents use the same model factory.
def get_chat_model():

    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is missing. "
            "Please configure your .env file."
        )

    return ChatOpenAI(
        model=OPENAI_MODEL,
        temperature=0
    )