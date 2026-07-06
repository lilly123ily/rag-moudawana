from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHROMA_PATH = PROJECT_ROOT / "data" / "processed" / "chroma"
CODE_FAMILLE = PROJECT_ROOT / "data" / "raw" / "Codefamille_06.pdf"
CHUNK_PATH = PROJECT_ROOT / "data" / "processed" / "chunks.json"
COLLECTION_NAME = "moudawana"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_API_KEY is None:
    raise ValueError("OPENAI_API_KEY not found in .env")