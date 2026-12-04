
from src.retriever import retrieve_knowledge

query = "My payment was deducted but my order is still pending."

results = retrieve_knowledge(query)

print("\nRetrieved Knowledge:\n")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result)
