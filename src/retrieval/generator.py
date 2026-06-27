# input: user query + retrieved documents
# output:  LLM answer

#read documentation
#inspect examples
#read source code
#study similar projects
#experiment
import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
from retriever import retrieve, get_collection

CHROMA_PATH = "C:/Users/HP/Desktop/RAG/rag-moudawana/data/processed/chroma"
COLLECTION_NAME = "moudawana"

collection = get_collection()

prompt = "Quel parent garde les enfants après le divorce?"
docs = retrieve(prompt, collection, top_k=5) 
context = []

for doc in docs:
    context.append(doc['text'])

context_text = "\n\n".join(context)
full_input = f"Context:\n{context_text}\n\nQuestion:\n{prompt}"

client = OpenAI()
response = client.responses.create(
    model= 'gpt-5.4-mini-2026-03-17',
    instructions="You're an assistant that answers user's questions based on context",
    input=[
        {"role": "user", "content": full_input}
    ]
)

print(response.output_text)