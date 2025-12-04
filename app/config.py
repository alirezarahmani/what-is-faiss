from pathlib import Path
from pydantic import BaseModel
import os

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseModel):
    data_path: Path = BASE_DIR / "data" / "listings.csv"
    model_name: str = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    index_path: Path = BASE_DIR / "data" / "faiss_index.bin"
    embedding_dim: int | None = None
    top_k: int = 10

settings = Settings()