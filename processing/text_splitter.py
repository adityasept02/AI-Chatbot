from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_documents(docs_list):
    text_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=512, chunk_overlap=50
    )
    return text_splitter.split_documents(docs_list)
