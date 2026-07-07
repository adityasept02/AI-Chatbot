# config.py
import os
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

class Config:
    # Groq API Configuration
    GROQ_API_KEY = os.getenv('GROQ_API_KEY')
    
    # Other API keys can be added similarly
    # OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    
    @classmethod
    def validate_api_key(cls, key_name):
        """
        Validate that an API key is present
        
        Args:
            key_name (str): Name of the API key to validate
        
        Raises:
            ValueError: If the API key is not set
        """
        key = getattr(cls, key_name, None)
        if not key:
            raise ValueError(f"{key_name} is not set. Please check your environment variables.")
        return key