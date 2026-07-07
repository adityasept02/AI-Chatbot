from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from typing import Dict, Any

def create_custom_prompt() -> PromptTemplate:
    """Create a custom prompt for document-based Q&A."""
    template = """You are a helpful AI assistant trained on a specific document. 
    Your goal is to provide accurate and concise answers based on the context provided.

    Context: {context}
    Question: {question}
    Helpful Answer:"""
    
    return PromptTemplate(template=template, input_variables=["context", "question"])

def query_handler(question: str, chatbot, fallback_response: str = "Sorry, I cannot answer this question.") -> Dict[str, Any]:
    """Query handler with error handling and document sources."""
    try:
        # Get response from chatbot
        response = chatbot.invoke({"query":question})
        # Get source documents
        sources = [
            {"content": doc.page_content[:200] + "...", "source": doc.metadata.get('source', 'Unknown')}
            for doc in chatbot.retriever.get_relevant_documents(question)
        ]
        # Return answer and sources
        return {"answer": response.get("result"), "sources": sources}
    
    except Exception as e:
        print(f"Error in query_handler: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"answer": fallback_response, "error": str(e)}
