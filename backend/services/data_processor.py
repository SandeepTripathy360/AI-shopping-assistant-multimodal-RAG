import ast
import pandas as pd


class DataProcessor:
    """
    Handles reading, cleaning and preparing the product
    and review datasets before they are stored in ChromaDB.
    """

    def __init__(self, products_path, reviews_path):

        self.products_path = products_path
        self.reviews_path = reviews_path

    # =====================================================
    # Load CSV Files
    # =====================================================

    def load_data(self):

        print("\nLoading datasets...\n")

        products = pd.read_csv(self.products_path)
        reviews = pd.read_csv(self.reviews_path)

        # Remove accidental spaces in column names
        products.columns = products.columns.str.strip()
        reviews.columns = reviews.columns.str.strip()

        print(f"Products Loaded : {len(products)}")
        print(f"Reviews Loaded  : {len(reviews)}")

        return products, reviews

    # =====================================================
    # Clean Product Dataset
    # =====================================================

    def clean_products(self, products):

        # Replace missing values
        products = products.fillna("")

        required_columns = [

            "asin",

            "title",

            "brand_name",

            "breadcrumbs",

            "about_item",

            "product_description",

            "customer_review_summary",

            "price_value",

            "rating_stars",

            "availability",

            "seller_name",

            "manufacturer",

            "product_url",

            "all_images"

        ]

        products = products[required_columns]

        # Remove duplicate products
        products = products.drop_duplicates(
            subset="asin"
        )

        print(f"\nProducts After Cleaning : {len(products)}")

        return products

    # =====================================================
    # Clean Review Dataset
    # =====================================================

    def clean_reviews(self, reviews):

        reviews = reviews.fillna("")

        required_columns = [

            "productASIN",

            "reviewTitle",

            "cleaned_review_text",

            "rating",

            "helpfulVoteCount",

            "verifiedPurchase",

            "sentiment_score"

        ]

        reviews = reviews[required_columns]

        # Convert numeric columns safely
        reviews["helpfulVoteCount"] = pd.to_numeric(
            reviews["helpfulVoteCount"],
            errors="coerce"
        ).fillna(0)

        reviews["sentiment_score"] = pd.to_numeric(
            reviews["sentiment_score"],
            errors="coerce"
        ).fillna(0)

        # Remove duplicate reviews
        reviews = reviews.drop_duplicates()

        print(f"Reviews After Cleaning : {len(reviews)}")

        return reviews
    # =====================================================
    # Calculate Review Score
    # =====================================================

    def calculate_review_score(self, row):

        helpful_votes = row["helpfulVoteCount"]

        review_length = len(str(row["cleaned_review_text"]))

        verified_bonus = 10 if bool(row["verifiedPurchase"]) else 0

        score = helpful_votes + verified_bonus + (review_length / 100)

        return score


    # =====================================================
    # Merge Reviews with Products
    # =====================================================

    def merge_reviews(self, products, reviews):

        print("\nSelecting best reviews...")

        # Calculate score for every review
        reviews["review_score"] = reviews.apply(
            self.calculate_review_score,
            axis=1
        )

        grouped_reviews = []

        grouped = reviews.groupby("productASIN")

        for asin, group in grouped:

            # Sort reviews based on score
            group = group.sort_values(
                by="review_score",
                ascending=False
            )

            # Keep only Top-5 reviews
            top_reviews = group.head(5)

            review_document = ""

            for index, (_, review) in enumerate(
                top_reviews.iterrows(),
                start=1
            ):

                verified = (
                    "Yes"
                    if review["verifiedPurchase"]
                    else "No"
                )

                review_document += f"""
                -------------------------------
                Review {index}

                Title:
                {review['reviewTitle']}

                Rating:
                {review['rating']} 

                Verified Purchase:
                {verified}

                Helpful Votes:
                {review['helpfulVoteCount']}
                
                Review Score:
                {round(review['review_score'], 2)}

                Review:
                {review['cleaned_review_text']}
                """

            average_sentiment = round(
                top_reviews["sentiment_score"].mean(),
                2
            )

            grouped_reviews.append({

                "asin": asin,

                "reviews": review_document,

                "avg_sentiment": average_sentiment

            })

        review_dataframe = pd.DataFrame(grouped_reviews)

        merged_dataframe = products.merge(

            review_dataframe,

            on="asin",

            how="left"

        )

        merged_dataframe = merged_dataframe.fillna("")

        print("Products merged successfully.")

        return merged_dataframe
    # =====================================================
    # Parse Image URLs
    # =====================================================

    def parse_image_urls(self, image_string):

        if pd.isna(image_string) or image_string == "":
            return []

        try:
            urls = ast.literal_eval(image_string)

            if isinstance(urls, list):

                # Keep only first two images
                return urls[:2]

        except Exception:
            pass

        return []


    # =====================================================
    # Clean About Item
    # =====================================================
    def clean_about_item(self, about_item):
        if pd.isna(about_item) or about_item == "":
            return ""

        about = str(about_item)

        keywords = [
            "Premium Comfort:",
            "Effortless Style:",
            "Exceptional Value:",
            "Perfect Fit:",
            "Easy Care:"
        ]

        for key in keywords:
            about = about.replace(key, f"\n• {key}")

        return about.strip()


    # =====================================================
    # Extract Category
    # =====================================================

    def extract_categories(self, breadcrumb):

        if pd.isna(breadcrumb) or breadcrumb == "":

            return "Unknown", "Unknown"

        parts = [
            x.strip()
            for x in breadcrumb.split("›")
        ]

        main_category = parts[0]

        sub_category = parts[-1]

        return main_category, sub_category


    # =====================================================
    # Create Product Documents
    # =====================================================

    def create_documents(self, dataframe):

        print("\nCreating Product Documents...\n")

        documents = []

        for _, row in dataframe.iterrows():

            main_category, sub_category = self.extract_categories(
                row["breadcrumbs"]
            )

            about = self.clean_about_item(
                row["about_item"]
            )

            image_urls = self.parse_image_urls(
                row["all_images"]
            )
            # Format rating
            try:
                rating = float(str(row["rating_stars"]).split()[0])
            except:
                rating = 0.0

            document = f"""
================ PRODUCT ================

Product Name:
{row['title']}

Brand:
{row['brand_name']}

Main Category:
{main_category}

Sub Category:
{sub_category}

Price:
${row['price_value']}

Availability:
{row['availability']}

Rating:
{row['rating_stars']}

Manufacturer:
{row['manufacturer']}

Seller:
{row['seller_name']}

================ FEATURES ================

{about}

================ DESCRIPTION ================

{row['product_description']}

================ REVIEW SUMMARY ================

{row['customer_review_summary']}

================ TOP CUSTOMER REVIEWS ================

{row['reviews']}

================ SENTIMENT ================

Average Sentiment:
{row['avg_sentiment']}

================ IMAGE CAPTIONS ================

(To be generated during image processing)
"""     
            brand = row["brand_name"]

            brand = (
                brand.replace("Brand:", "")
                    .replace("Store", "")
                    .strip()
)
            metadata = {

                "asin": row["asin"],

                "brand": brand,

                "main_category": main_category,

                "subcategory": sub_category,

                "price": float(row["price_value"]) if row["price_value"] != "" else 0,

                "rating": rating,

                "availability": row["availability"],

                "manufacturer": row["manufacturer"],

                "seller": row["seller_name"]

            }

            documents.append({

                "document": document,

                "metadata": metadata,

                "image_urls": image_urls

            })

        print(f"Created {len(documents)} product documents.")

        return documents