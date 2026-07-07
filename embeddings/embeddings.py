from langchain.embeddings import FastEmbedEmbeddings

def get_embedding_model():
    return FastEmbedEmbeddings(model_name="BAAI/bge-base-en-v1.5")
