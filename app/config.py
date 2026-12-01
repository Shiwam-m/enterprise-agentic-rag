import os 
from dotenv import load_dotenv 

load_dotenv()

# These are my .env 
class Settings:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") 
    GEMINI_FALLBACK_API_KEY = os.getenv("GEMINI_FALLBACK_API_KEY")

    QDRANT_COLLECTION = "enterprise_rag"
    QDRANT_URL = os.getenv("QDRANT_URL") 
    QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
    # QDRANT_CLUSTER_ENDPOINT = os.getenv("QDRANT_CLUSTER_ENDPOINT")

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    # GROQ_MODEL = "Llama 3.3 70B Versatile"
    GROQ_MODEL = "openai/gpt-oss-120b"
    GROQ_FALLBACK_API_KEY = os.getenv("GROQ_FALLBACK_API_KEY")

    PORTKEY_API_KEY = os.getenv("PORTKEY_API_KEY")                                                                                  
    PORTKEY_PRIMARY_CONFIG_ID = os.getenv("PORTKEY_PRIMARY_CONFIG_ID")
    PORTKEY_GROQ_INTEGRATION_SLUG = os.getenv("PORTKEY_GROQ_INTEGRATION_SLUG")

settings = Settings()
