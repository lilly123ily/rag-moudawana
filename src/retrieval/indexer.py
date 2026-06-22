import json
import os
from embedder import embed_batch
import chromadb
import pandas as pd

DATA_PATH = "C:/Users/HP/Desktop/RAG/rag-moudawana/data/raw/chunks.json"
CHROMA_PATH = "C:/Users/HP/Desktop/RAG/rag-moudawana/data/processed/chroma"

def load_chunks(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def build_document(chunk: dict) -> str:
    parts = [
        #str(chunk.get("livre") or ""),
        #str(chunk.get("titre") or ""),
        #str(chunk.get("chapter") or ""),
        #str(chunk.get("section") or ""),
        str(chunk.get("article") or ""),
        str(chunk.get("text") or ""),
    ]
    return " ".join(p for p in parts if p and p != "nan").strip()

def index_chunks(chunks: list[dict], collection):
    documents = [build_document(c) for c in chunks]
    embeddings = embed_batch(documents)
    ids = [str(c["chunk_id"]) for c in chunks]
    metadatas = [
        {
            "article": c.get("article") or "",
            "livre": c.get("livre") or "",
            "titre": c.get("titre") or "",
            "chapter": c.get("chapter") or "",
            "section": c.get("section") or "",
            "page": c.get("page") or 0,
        }
        for c in chunks
    ]

    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas,
    )
    print(f"Indexed {len(chunks)} chunks.")

if __name__ == "__main__":
    os.makedirs(CHROMA_PATH, exist_ok=True)

    chunks = load_chunks(DATA_PATH)

    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_or_create_collection(name="moudawana")

    index_chunks(chunks, collection)