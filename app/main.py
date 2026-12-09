
# Run:  uvicorn app.main:app --reload     (from the project root, after running the notebook)
import pickle, math, re
from collections import Counter, defaultdict
from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="KhmerLaw Search")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
STATE = pickle.load(open("data/processed/artifacts.pkl", "rb"))

@app.get("/health")
def health(): return {"articles": len(STATE["articles"])}

@app.get("/search")
def search(q: str, method: str = Query("bm25", pattern="^(bm25|tfidf|dense|hybrid)$"), k: int = 10):
    raise NotImplementedError("wire retrievers from irlib.py here")

@app.get("/boolean")
def boolean(q: str, k: int = 20):
    raise NotImplementedError("wire boolean_search from irlib.py here")
