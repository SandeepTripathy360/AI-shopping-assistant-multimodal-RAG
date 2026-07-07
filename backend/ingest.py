from services.data_processor import DataProcessor
from config import PRODUCTS_CSV, REVIEWS_CSV
from services.image_downloader import ImageDownloader
from config import PRODUCT_IMAGE_FOLDER
from services.vision import VisionService
from config import GOOGLE_API_KEY


def main():

    print("=" * 70)
    print("        MULTIMODAL E-COMMERCE RAG - DATA INGESTION")
    print("=" * 70)

    # -----------------------------------------
    # Initialize Processor
    # -----------------------------------------

    processor = DataProcessor(
        PRODUCTS_CSV,
        REVIEWS_CSV
    )

    # -----------------------------------------
    # Load Dataset
    # -----------------------------------------

    products, reviews = processor.load_data()

    # -----------------------------------------
    # Clean Dataset
    # -----------------------------------------

    products = processor.clean_products(products)

    reviews = processor.clean_reviews(reviews)

    # -----------------------------------------
    # Merge Reviews with Products
    # -----------------------------------------

    merged_products = processor.merge_reviews(
        products,
        reviews
    )

    # -----------------------------------------
    # Create Documents
    # -----------------------------------------

    documents = processor.create_documents(
        merged_products
    )
    downloader = ImageDownloader(
        PRODUCT_IMAGE_FOLDER
    )

    documents = downloader.download_images(
        documents
    )
    print("\nDownloaded Images\n")

    print(documents[0]["local_images"])
    from services.vector_builder import VectorBuilder

    from config import (VECTOR_DB_PATH,COLLECTION_NAME, GOOGLE_API_KEY)

    builder = VectorBuilder(VECTOR_DB_PATH, COLLECTION_NAME)

    vectorstore = builder.build_vectorstore(documents)
    # -----------------------------------------
    # Summary
    # -----------------------------------------

    print("\n" + "=" * 70)

    print(f"Total Product Documents : {len(documents)}")

    print("=" * 70)

    # -----------------------------------------
    # Display First Product
    # -----------------------------------------

    first = documents[0]

    print("\nFIRST PRODUCT\n")

    print("=" * 70)

    print("\nMetadata\n")

    for key, value in first["metadata"].items():
        print(f"{key}: {value}")

    print("\nImage URLs\n")
    for url in first["image_urls"]:
        print(url)

    print("\nDocument Preview\n")

    print("-" * 70)

    print(first["document"][:2500])

    print("-" * 70)

    print("\nData ingestion completed successfully.\n")


if __name__ == "__main__":
    main()