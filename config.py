"""All settings in one place."""
import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DB_PATH = BASE_DIR / "simple_chatbot_db"
COLLECTION_NAME = "my_docs"
RULES_PATH = BASE_DIR / "eligibility.json"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 5
HISTORY_LIMIT = 6
ANSWER_TIMEOUT = 90
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
NOT_FOUND = "I couldn't find that in the uploaded documents."


def setup_logging():
    """Detailed logs go to logs/campusguide.log (never to stdout: MCP uses it)."""
    root = logging.getLogger("campusguide")
    if not root.handlers:
        (BASE_DIR / "logs").mkdir(exist_ok=True)
        handler = RotatingFileHandler(BASE_DIR / "logs" / "campusguide.log",
                                      maxBytes=1_000_000, backupCount=2, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
        root.addHandler(handler)
        root.setLevel(logging.INFO)
    return root
