import logging

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from app.services import ingest_pdf_bytes
from app.agents.graph import ask_question

app=FastAPI(title="Enterprise Knowledge Assistant",version="1.0.0",
            description="A FastAPI application for ingesting PDF documents and querying them using a knowledge graph.")
logger = logging.getLogger(__name__)

class QueryRequest(BaseModel):
    question:str=Field(min_length=3,max_length=2000,
                       description="The question to ask the knowledge graph.")

@app.get("/health",summary="Health Check Endpoint",description="Returns a simple message indicating that the service is running.")
def health():
    return {"status":"ok","message":"Enterprise Knowledge Assistant is running."}

@app.post("/documents/upload",summary="Ingest PDF Document",description="Ingests a PDF document, extracts text, splits it into chunks, and indexes it for retrieval.")
async def upload_document(file:UploadFile=File(...,description="The PDF file to be ingested.")):
    try:
        content=await file.read()
        #in the method where await function call is run wil the rest of the method code wait to execute until the awat call returns?
        #Yes. Within that coroutine, execution pauses at await and continues with the next line after the awaited call finishes and returns.
        #While it’s paused, the event loop can run other coroutines, so the whole program doesn’t necessarily wait.
        return ingest_pdf_bytes(file.filename or "document.pdf",content)
    except Exception as exc:
        raise HTTPException(status_code=400,detail=str(exc))
                            #detail=f"An error occurred during document ingestion: {str(e)}")

# Mandatory field validation.
# String type validation.
# Minimum and maximum length validation.
# Descriptive API documentation.

# class QueryRequest(BaseModel):
#     question: str = Field(
#         ...,
#         min_length=3,
#         max_length=2000,
#         description="The question to ask the knowledge graph."
#     )

@app.post("/query")
def query_documents(request:QueryRequest):
    try:
        return ask_question(request.question)
    except Exception as exc:
        logger.exception("Query failed")
        raise HTTPException(status_code=500,detail=str(exc))
