from langchain.vectorstores import Chroma
from embeddings.embeddings import get_embedding_model

def initialize_vector_store(doc_splits):
    embed_model = get_embedding_model()
    return Chroma.from_documents(
        documents=doc_splits,
        embedding=embed_model,
        collection_name="pdf-knowledge-base"
)
