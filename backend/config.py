import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Dataset Paths
PRODUCTS_CSV = "data/products.csv"
REVIEWS_CSV = "data/reviews.csv"

# Download Folders
PRODUCT_IMAGE_FOLDER = "downloads/product_images"
REVIEW_IMAGE_FOLDER = "downloads/review_images"

# Vector Database
VECTOR_DB_PATH = "vectorstore"
COLLECTION_NAME = "ecommerce_products"

# Maximum images per product
MAX_IMAGES_PER_PRODUCT = 2

# Retrieval
TOP_K = 5