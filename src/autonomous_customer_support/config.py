import os
from dotenv import load_dotenv


load_dotenv(override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "data/chroma_db")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

CONFIDENCE_THRESHOLD = 0.75
ESCALATION_THRESHOLD = 0.65