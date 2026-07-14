from backend.services.vision import VisionService


class ImageQueryProcessor:

    def __init__(self, api_key):

        self.vision = VisionService(api_key)

    def process(
        self,
        image_path,
        question=""
    ):

        image_description = self.vision.generate_caption(
            image_path
        )

        return {

            "image_description": image_description,

            "question": question

        }