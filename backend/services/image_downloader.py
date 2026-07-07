import os
import requests
from tqdm import tqdm


class ImageDownloader:

    def __init__(self, download_folder):

        self.download_folder = download_folder

        os.makedirs(
            self.download_folder,
            exist_ok=True
        )

    # -----------------------------------------
    # Download a single image
    # -----------------------------------------

    def download_image(self, url, save_path):

        try:

            response = requests.get(
                url,
                timeout=15
            )

            if response.status_code == 200:

                with open(save_path, "wb") as f:
                    f.write(response.content)

                return True

        except Exception:
            pass

        return False

    # -----------------------------------------
    # Download images for all products
    # -----------------------------------------

    def download_images(self, documents):

        print("\nDownloading Product Images...\n")

        downloaded = 0
        skipped = 0
        failed = 0

        for document in tqdm(documents):

            asin = document["metadata"]["asin"]

            image_urls = document["image_urls"]

            product_folder = os.path.join(
                self.download_folder,
                asin
            )

            os.makedirs(
                product_folder,
                exist_ok=True
            )

            local_images = []

            for i, url in enumerate(image_urls, start=1):

                filename = f"image_{i}.jpg"

                image_path = os.path.join(
                    product_folder,
                    filename
                )

                # Skip already downloaded images
                if os.path.exists(image_path):

                    skipped += 1

                    local_images.append(image_path)

                    continue

                success = self.download_image(
                    url,
                    image_path
                )

                if success:

                    downloaded += 1

                    local_images.append(image_path)

                else:

                    failed += 1

            document["local_images"] = local_images

        print("\nDownload Summary")
        print("------------------------")
        print(f"Downloaded : {downloaded}")
        print(f"Skipped    : {skipped}")
        print(f"Failed     : {failed}")

        return documents