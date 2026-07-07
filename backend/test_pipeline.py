from config import GOOGLE_API_KEY, VECTOR_DB_PATH, COLLECTION_NAME

from services.query_processor import QueryProcessor
from services.retriever import ProductRetriever

processor = QueryProcessor(GOOGLE_API_KEY)

retriever = ProductRetriever(
    VECTOR_DB_PATH,
    COLLECTION_NAME
)

query = "Suggest polo shirts other than Nike under $40"

parsed_query = processor.process(query)

print("=" * 70)
print("Parsed Query")
print("=" * 70)
print(parsed_query)

results = retriever.search(
    query=parsed_query["query"],
    filters=parsed_query,
    k=20        # retrieve more because exclusions happen later
)

print()
print("=" * 70)
print("Retrieved Products")
print("=" * 70)

for i, (doc, score) in enumerate(results[:5], start=1):

    print("\n" + "-" * 70)
    print(f"Product {i}")
    print("Distance:", round(score, 4))
    print("Brand:", doc.metadata["brand"])
    print("Price:", doc.metadata["price"])
    print("Rating:", doc.metadata["rating"])
    print()

    print(doc.page_content[:400])