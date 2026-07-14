from services.retriever import ProductRetriever
from config import VECTOR_DB_PATH, COLLECTION_NAME

retriever = ProductRetriever(
    VECTOR_DB_PATH,
    COLLECTION_NAME
)

results = retriever.search(
    query="shirt",
    filters={},
    k=5
)

for i, (doc, score) in enumerate(results, start=1):
    print("=" * 70)
    print(f"Result {i}")
    print(doc.metadata)