#!/usr/bin/env python3
import warnings
warnings.filterwarnings('ignore')

from llm.chatbot import get_chatbot
from llm.query_handler import query_handler
from vectorstore.chroma_store import initialize_vector_store
from loaders.pdf_loaders import load_pdf
from processing.text_splitter import split_documents

try:
    pdf_path = 'docs/input.pdf'
    docs_list = load_pdf(pdf_path)
    doc_splits = split_documents(docs_list)
    vectorstore = initialize_vector_store(doc_splits)
    chatbot = get_chatbot(vectorstore)
    
    result = query_handler('What is this document about?', chatbot)
    
    if result.get('answer') != 'Sorry, I cannot answer this question.':
        print('✓ Query successful!')
        print('Answer:', result.get('answer', 'N/A')[:300])
    else:
        print('✗ Still returning fallback')
        if result.get('error'):
            error = result.get('error', '')
            if 'decommissioned' in error:
                print('ERROR: This model is also decommissioned')
            else:
                print('Error:', error[:300])
except Exception as e:
    print(f'Exception: {str(e)[:300]}')
