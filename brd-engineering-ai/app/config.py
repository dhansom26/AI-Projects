
import os
from dotenv import load_dotenv

# Load values from the .env file
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# Stop early if the API key is missing
if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. Please configure it in the .env file."
    )
