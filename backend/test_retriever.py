from services.retriever import ProductRetriever
from config import VECTOR_DB_PATH, COLLECTION_NAME


retriever = ProductRetriever(

    VECTOR_DB_PATH,

    COLLECTION_NAME

)

results = retriever.search_with_scores(
    query="comfortable polo shirt",
    k=5
)

for index, (doc, score) in enumerate(results, start=1):

    print("=" * 70)

    print(f"Result {index}")

    print("Similarity Score :", score)

    print(doc.metadata)

    print()

    print(doc.page_content[:500])