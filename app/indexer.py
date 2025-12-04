import faiss
import numpy as np
import pandas as pd
from .config import settings
from .embeddings import encode_texts

def load_listings():
    df = pd.read_csv(settings.data_path)
    return df

def build_index(df):
    texts = (
        df["title"].fillna("").astype(str)
        + " | "
        + df["description"].fillna("").astype(str)
        + " | city: "
        + df["city"].fillna("").astype(str)
    ).tolist()

    embeddings = encode_texts(texts)
    dim = embeddings.shape[1]

    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    settings.embedding_dim = dim
    return index, embeddings

def persist_index(index):
    faiss.write_index(index, str(settings.index_path))

def load_index():
    return faiss.read_index(str(settings.index_path))