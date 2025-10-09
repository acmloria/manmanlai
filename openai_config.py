import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def get_openai_client() -> OpenAI:
    """
    Returns a configured OpenAI client.
    Ensure OPENAI_API_KEY is set in your environment
    """
    try:
        return OpenAI()
    
    except Exception as e:
        raise RuntimeError(f"Failed to initialize OpenAI client: {e}")