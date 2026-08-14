import pandas as pd
import sys 
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from config import CHROMA_PATH, COLLECTION_NAME
from retrieval.retriever import get_collection, retrieve

EVAL_SET = Path(__file__).parent /  "eval_set.csv"
EVAL_RESULT = Path(__file__).parent / "eval_results.csv"

collection = get_collection()
eval_df = pd.read_csv(EVAL_SET)

results = []
for index, row in eval_df.iterrows():
    question = row['question']
    expected = row['expected_articles']
    retrieved = retrieve(question, collection, top_k=5)
    retrieved_articles = [r['metadata']['article'] for r in retrieved]
    results.append(
        {
            'question': question,
            'expected': expected,
            'retrieved': retrieved_articles
        }
    )

results_df = pd.DataFrame(results)
results_df.to_csv(EVAL_RESULT, index=False)

hits = 0
misses = 0

for index, row in results_df.iterrows():
    if row['expected'] == 'NONE':
        continue

    retrieved = row['retrieved'] 
    expected_articles = [a.strip() for a in str(row['expected']).split(',')]

    if any(article in retrieved for article in expected_articles):
        hits += 1
    else:
        misses += 1
        
total = hits + misses
retrieval_at_5 = 100 * hits / total if total > 0 else 0
print(f"Retrieval@5: {hits}/{total} ({retrieval_at_5:.1f}%)")

print(f"Retrieval@5: {hits}/{total} ({retrieval_at_5:.1f}%)")
