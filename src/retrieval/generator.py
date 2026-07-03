import os
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
from retriever import retrieve, get_collection

def generate_answer(prompt: str, collection, top_k: int = 5) -> str:
    docs = retrieve(prompt, collection, top_k=top_k) 
    context = "\n\n".join(doc["text"] for doc in docs)
    full_input = f"Context:\n{context}\n\nQuestion:\n{prompt}"

    client = OpenAI()
    response = client.responses.create(
        model= 'gpt-5.4-mini-2026-03-17',
        instructions="You're an assistant that answers user's questions based on context",
        input=[{"role": "user", "content": full_input}]
    )
    return response.output_text


if __name__ == "__main__":
    collection = get_collection()
    prompt = "j'ai besoin de combien d'argent pour un divorce?"
    answer = generate_answer(prompt, collection)
    print(answer)