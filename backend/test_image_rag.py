from services.rag import ShoppingRAG
from config import *

rag = ShoppingRAG(
    GOOGLE_API_KEY,
    VECTOR_DB_PATH,
    COLLECTION_NAME
)

response = rag.ask_with_image(

    image_path="downloads/product_images/B0B59BJG6Y/image_1.jpg",

    question="Find similar products under $40"

)

print(response)