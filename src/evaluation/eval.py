import pandas as pd
import ast

import chromadb

import sys
sys.path.append("../retrieval")
from retriever import get_collection, retrieve

CHROMA_PATH = "C:/Users/HP/Desktop/RAG/rag-moudawana/data/processed/chroma"
COLLECTION_NAME = "moudawana"

eval_data = "eval_set.csv"

collection = get_collection()
eval_df = pd.read_csv(eval_data)

results = []
for index, row in eval_df.iterrows():
    question = row['question']
    expected = row['expected_articles']
    retrieved = retrieve(question, collection, 5)
    retrieved_articles = [r['metadata']['article'] for r in retrieved]
    results.append(
        {
            'question': question,
            'expected': expected,
            'retrieved': retrieved_articles
        }
    )

results_df = pd.DataFrame(results)
results_df.to_csv("eval_results.csv", index=False)

hits = 0
misses = 0

for index, row in results_df.iterrows():
    if row['expected'] == 'NONE':
        continue

    retrieved = row['retrieved']  # already a list, no ast needed
    expected_articles = [a.strip() for a in row['expected'].split(',')]

    if any(article in retrieved for article in expected_articles):
        hits += 1
    else:
        misses += 1
        
total = hits + misses
retrieval_at_5 = 100 * hits / total
print(f"Retrieval@5: {hits}/{total} ({retrieval_at_5:.1f}%)")

