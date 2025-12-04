import faiss
import pandas as pd
from .config import settings
from .embeddings import encode_texts
from .indexer import load_listings, build_index, load_index

class SearchEngine:
    def __init__(self):
        self.df=None
        self.index=None

    def init(self, force_rebuild=False):
        self.df = load_listings()
        if force_rebuild or not settings.index_path.exists():
            index,_ = build_index(self.df)
            self.index=index
            from .indexer import persist_index
            persist_index(self.index)
        else:
            self.index=load_index()

    def search(self, query, top_k=None):
        if top_k is None:
            top_k=settings.top_k

        qv = encode_texts([query])
        scores, idxs = self.index.search(qv, top_k)
        results=[]
        for score, idx in zip(scores[0], idxs[0]):
            if idx<0: continue
            row=self.df.iloc[int(idx)]
            results.append({
                "score": float(score),
                "id": int(row["id"]),
                "title": row["title"],
                "description": row["description"],
                "city": row["city"],
                "price": float(row["price"]),
                "bedrooms": int(row["bedrooms"]),
                "bathrooms": float(row["bathrooms"]),
            })
        return results

search_engine=SearchEngine()