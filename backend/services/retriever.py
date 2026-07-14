from warnings import filters

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


class ProductRetriever:

    def __init__(self,persist_directory,collection_name):

        self.embeddings = HuggingFaceEmbeddings(

            model_name="BAAI/bge-small-en-v1.5"

        )

        self.vectorstore = Chroma(

            persist_directory=persist_directory,

            embedding_function=self.embeddings,

            collection_name=collection_name

        )
    def search(
    self,
    query,
    filters=None,
    k=5
):

        if filters is None:
            filters = {}

        conditions = []

        # -----------------------------
        # Include Brand
        # -----------------------------

        if filters.get("include_brand"):

            conditions.append({
                "brand": filters["include_brand"]
            })

        # -----------------------------
        # Include Category
        # -----------------------------

        if filters.get("include_category"):

            conditions.append({
                "subcategory": filters["include_category"]
            })

        # -----------------------------
        # Minimum Rating
        # -----------------------------
        if filters.get("min_rating") is not None:

            conditions.append({
                "rating": {
                    "$gte": filters["min_rating"]
                }
            })
        # -----------------------------
        # Price
        # -----------------------------

        if filters.get("min_price") is not None:

            conditions.append({
                "price": {
                    "$gte": filters["min_price"]
                }
            })

        if filters.get("max_price") is not None:

            conditions.append({
                "price": {
                    "$lte": filters["max_price"]
                }
            })
        if len(conditions) == 0:

            chroma_filter = None

        elif len(conditions) == 1:

            chroma_filter = conditions[0]

        else:

            chroma_filter = {

                "$and": conditions

            }
        # -----------------------------
        # Retrieve from Chroma
        # -----------------------------
        print("CHROMA FILTER:", chroma_filter)

        results = self.vectorstore.similarity_search_with_score(
            query=query,
            k=k,
            filter=chroma_filter if chroma_filter else None
        )
        print("Retrieved:", len(results))
        # -----------------------------
        # Apply Exclusion Filters
        # -----------------------------

        filtered_results = []

        for doc, score in results:

            metadata = doc.metadata

            # Exclude Brand
            if filters.get("exclude_brand"):

                product_brand = metadata.get("brand", "").lower()

                if filters["exclude_brand"].lower() in product_brand:

                    continue

            # Exclude Category
            if filters.get("exclude_category"):

                product_category = metadata.get(
                    "subcategory",
                    ""
                ).lower()

                if filters["exclude_category"].lower() == product_category:

                    continue

            filtered_results.append((doc, score))

        return filtered_results