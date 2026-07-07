from config import *

from services.rag import ShoppingRAG


rag = ShoppingRAG(

    GOOGLE_API_KEY,

    VECTOR_DB_PATH,

    COLLECTION_NAME

)

question = "Recommend a polo shirt under $30 with good customer reviews."

answer = rag.ask(

    question

)

print()

print("=" * 70)

print("AI SHOPPING ASSISTANT")

print("=" * 70)

print()

print(answer)