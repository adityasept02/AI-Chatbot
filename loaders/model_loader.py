from config.config import Config
from langchain_groq import ChatGroq
from pydantic import BaseModel

# Validate and retrieve the API key
api_key = Config.validate_api_key('GROQ_API_KEY')


class MyCustomConfig(BaseModel):
    class Config:
        arbitrary_types_allowed = True

# Initialize the ChatGroq LLM


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
)