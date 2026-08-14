import chromadb
import sys 
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))
sys.path.append(str(Path(__file__).resolve().parent))


from embedder import embed_text 
from config import CHROMA_PATH, COLLECTION_NAME

def get_collection(chroma_path: str = CHROMA_PATH, collection_name: str = COLLECTION_NAME) :
    client = chromadb.PersistentClient(path=chroma_path)
    return client.get_or_create_collection(name=collection_name)


def retrieve(question: str, collection, top_k: int = 5) -> list[dict]:
    query_embedding = embed_text(question)

    results = collection.query(
        query_embeddings = [query_embedding],
        n_results = top_k
    )

    chunks = []
    for i in range(len(results["ids"][0])):
        chunks.append(
            {
                "chunk_id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "distance": results["distances"][0][i],
                "metadata": results["metadatas"][0][i],
            }
        )
    
    return chunks 

if __name__ == "__main__":
    collection = get_collection()

    question = "Quelles sont les conditions du marriage ?"
    results = retrieve(question, collection, top_k=3)

    print(f"Question: {question}\n")
    for r in results:
        article = r["metadata"].get("article") or "?"
        print(f"[{article}] (distance={r['distance']:.4f})")
        print(r["text"])
        print("---------")
