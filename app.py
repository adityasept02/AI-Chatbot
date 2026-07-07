from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from llm.query_handler import query_handler
from llm.chatbot import get_chatbot
from vectorstore.chroma_store import initialize_vector_store
from loaders.pdf_loaders import load_pdf
from processing.text_splitter import split_documents

app = FastAPI(
    title="Document Chatbot API",
    description="RAG-powered chatbot for document querying",
    version="1.0.0",
)

# Load and prepare chatbot (consider moving to startup event)
pdf_path = "docs/input.pdf"
try:
    docs_list = load_pdf(pdf_path)
    doc_splits = split_documents(docs_list)
    vectorstore = initialize_vector_store(doc_splits)
    chatbot = get_chatbot(vectorstore)
except Exception as e:
    print(f"Critical Error during chatbot initialization: {e}")
    chatbot = None

class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500, 
                          description="User's query with 3-500 characters")
    context: Optional[dict] = Field(None, description="Optional additional context")

class QueryResponse(BaseModel):
    answer: str
    sources: Optional[List[dict]] = None
    error: Optional[str] = None

@app.post("/query", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    """
    Process user query and return response from chatbot with enhanced error handling.
    """
    if not chatbot:
        raise HTTPException(
            status_code=500, 
            detail="Chatbot not initialized. Check server logs."
        )
    
    try:
        print(f"Received query: {request.question}")
        result = query_handler(
            question=request.question,
            chatbot=chatbot,
            fallback_response="I cannot confidently answer this question based on the available documents."
        )
        print(f"Query result: {result}")
        return QueryResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"An unexpected error occurred: {str(e)}"
        )

# Optional: Add health check endpoint
@app.get("/health")
async def health_check():
    """
    Simple health check endpoint to verify API availability.
    """
    return {
        "status": "healthy",
        "chatbot_initialized": chatbot is not None
    }