from .model import ImageCaptionModel
from PIL import Image

# Instantiate a single model instance for reuse
_caption_model = ImageCaptionModel()

def caption_image(image_path: str) -> str:
    """Load an image from the given path and return a generated caption.
    image_path: path to an image file (PNG, JPEG, etc.)
    """
    image = Image.open(image_path).convert("RGB")
    return _caption_model.generate_caption(image)
