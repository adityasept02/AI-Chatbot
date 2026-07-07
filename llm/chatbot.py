from langchain.chains import RetrievalQA
from loaders.model_loader import llm  # Or your preferred LLM
from .query_handler import create_custom_prompt
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_chatbot(vectorstore, temperature: float = 0.3):
    """
    Create a retrieval QA chatbot with a custom prompt and configurable parameters.

    Args:
        vectorstore: Configured vector store for document retrieval
        temperature: Controls randomness of LLM response (0.0-1.0)

    Returns:
        RetrievalQA: Configured chatbot instance
    """

    # Configure retriever
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 3,  # Number of documents to retrieve
        }
    )

    # Create the QA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # You can also try 'map_reduce', 'refine' depending on your use case
        retriever=retriever,
        return_source_documents=True
    )


    return qa_chain
