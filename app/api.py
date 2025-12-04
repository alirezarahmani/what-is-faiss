from fastapi import FastAPI, Query
from pydantic import BaseModel
from .search_service import search_engine

app = FastAPI(title="Mini Zillow FAISS Search", version="0.1.0")

class SearchResponseItem(BaseModel):
    score: float
    id: int
    title: str
    description: str
    city: str
    price: float
    bedrooms: int
    bathrooms: float

@app.on_event("startup")
def startup():
    search_engine.init()

@app.get("/search", response_model=list[SearchResponseItem])
def search(q: str = Query(...), k: int=10):
    return search_engine.search(q, k)