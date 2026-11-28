# Enterprise Knowledge Assistant (RAG + LangGraph)

A portfolio POC that answers questions using uploaded PDF documents. It uses:
- Python
- LangGraph for retrieval, relevance routing and answer generation
- OpenAI embeddings and chat completions
- ChromaDB for persistent vector storage
- FastAPI for backend endpoints
- Streamlit for a lightweight UI

## Architecture

`PDF upload -> text extraction -> chunking -> OpenAI embeddings -> ChromaDB`

`Question -> LangGraph retrieve -> relevance assessment -> (generate answer | fallback) -> citations`

## Requirements

- Python 3.11+
- OpenAI API key with API billing enabled
- Internet connection for model API calls

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set `OPENAI_API_KEY`.

## Run the backend

```powershell
uvicorn app.main:app --reload
```
.venv\Scripts\activate.bat
uvicorn app.main:app --reload

API docs: http://localhost:8000/docs

## Run the UI (in a second terminal)

```powershell
.venv\Scripts\Activate.ps1
streamlit run app/ui/streamlit_app.py
```

.venv\Scripts\activate.bat
streamlit run app/ui/streamlit_app.py

Open the Streamlit URL printed in the terminal.

## API examples

Upload a PDF:

```bash
curl -X POST "http://localhost:8000/documents/upload" \
  -F "file=@sample.pdf"
```
curl -X POST "http://localhost:8000/documents/upload" -F "file=@sample.pdf"

Ask a question:

```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"What does the document say about the approval process?\"}"
```


curl -X POST "http://localhost:8000/query" -H "Content-Type: application/json" -d "{\"question\":\"What does the document say about the approval process?\"}"
## How the graph works

1. `retrieve`: retrieves the top-k chunks from ChromaDB.
2. `assess`: checks the highest relevance score against a configurable threshold.
3. `generate`: asks the model to answer only from retrieved context and cite source labels.
4. `fallback`: returns an insufficient-evidence response when retrieved content is not relevant enough.

## Important limitations

- This POC extracts text PDFs; scanned PDFs require OCR, which is not included.
- Relevance threshold is a starting heuristic and must be calibrated against a representative evaluation set.
- Citations identify retrieved source documents and page numbers; they are not an independent proof that every generated statement is supported.
- The demo uses a local ChromaDB directory and is not configured for multi-user production access.
- Add authentication, file-size limits, malware scanning, tenant isolation, retention controls and stronger evaluation before exposing it to real users.
- Use synthetic or public documents only. Do not upload confidential or personal data.

## Suggested next enhancements

- Add document deletion and re-indexing.
- Add duplicate detection and per-user collections.
- Add OCR for scanned PDFs.
- Add streaming responses.
- Add LangGraph checkpointing for conversational sessions.
- Add retrieval evaluation using a curated question/ground-truth dataset.
- Add Docker deployment.

#Command Prompt
python -m venv .venv
.\.venv\Scripts\activate

pip install -r requirements.txt
cd tests
> pytest

python -m pytest tests/test_chunker.py
even python -m pytest  --- will work

python -c "import fastapi, uvicorn; print(fastapi.__version__)"

To make CMD your default terminal:
1. Open VS Code.
2. Press Ctrl + Shift + P.
3. Search for Terminal: Select Default Profile.
4. Select Command Prompt.
5. Open a new terminal.
Note:
- Use two separate terminals: one for FastAPI and another for Streamlit.
- Keep the backend terminal running while using the UI.
- If curl is not recognized, check that Windows has curl available in PATH.
- If you haven't created the virtual environment yet, run python -m venv .venv from your project root first.


#logger and diagnostics were added in graph.py,nodes.py and main.py
http://localhost:8501/

http://127.0.0.1:8000/docs

