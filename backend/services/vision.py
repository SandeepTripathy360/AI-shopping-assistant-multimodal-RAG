import os
import json
from PIL import Image
import google.generativeai as genai


class VisionService:

    def __init__(self, api_key):

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    # -----------------------------------
    # Generate caption for one image
    # -----------------------------------

    def generate_caption(self, image_path):

        image = Image.open(image_path)

        prompt = """
You are an e-commerce assistant.

Describe ONLY the product.

Mention:

- Product type
- Color
- Material (if visible)
- Pattern
- Sleeve style
- Collar
- Buttons
- Logo
- Important design details

Ignore:

- background
- model
- lighting
- camera angle

Maximum 80 words.
"""

        response = self.model.generate_content(
            [prompt, image]
        )

        return response.text.strip()

    # -----------------------------------
    # Save captions
    # -----------------------------------

    def save_captions(self, folder, captions):

        file = os.path.join(
            folder,
            "captions.json"
        )

        with open(file, "w") as f:

            json.dump(
                captions,
                f,
                indent=4
            )

    # -----------------------------------
    # Load captions
    # -----------------------------------

    def load_captions(self, folder):

        file = os.path.join(
            folder,
            "captions.json"
        )

        if os.path.exists(file):

            with open(file) as f:

                return json.load(f)

        return None
    # -----------------------------------
    # Caption one product
    # -----------------------------------

    def caption_product(self, product_folder):

        # Check if captions already exist
        cached = self.load_captions(product_folder)

        if cached is not None:
            return cached

        captions = {}

        images = sorted(
            [
                file for file in os.listdir(product_folder)
                if file.endswith(".jpg")
            ]
        )

        for image_name in images:

            image_path = os.path.join(
                product_folder,
                image_name
            )

            print(f"Captioning {image_name}...")

            caption = self.generate_caption(
                image_path
            )

            captions[image_name] = caption

        self.save_captions(
            product_folder,
            captions
        )

        return captions


    # -----------------------------------
    # Caption all products
    # -----------------------------------

    def caption_all_products(self, documents):

        print("\nGenerating Image Captions...\n")

        for document in documents:

            if "local_images" not in document:
                continue

            if len(document["local_images"]) == 0:
                continue

            product_folder = os.path.dirname(
                document["local_images"][0]
            )

            captions = self.caption_product(
                product_folder
            )

            document["image_captions"] = list(
                captions.values()
            )

        print("Image caption generation completed.\n")

        return documents