from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs_list = []
    for doc in loader.lazy_load():
        docs_list.append(doc)
    return docs_list
