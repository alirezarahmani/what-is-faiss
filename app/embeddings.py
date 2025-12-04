from functools import lru_cache
from typing import List
from sentence_transformers import SentenceTransformer
import numpy as np
from .config import settings

@lru_cache(maxsize=1)
def get_model():
    return SentenceTransformer(settings.model_name)

def encode_texts(texts: List[str]) -> np.ndarray:
    model = get_model()
    emb = model.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    return emb.astype("float32")