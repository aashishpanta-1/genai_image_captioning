import torch
from transformers import BlipProcessor, BlipForConditionalGeneration

class ImageCaptionModel:
    def __init__(self, model_name="Salesforce/blip-image-captioning-base"):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.processor = BlipProcessor.from_pretrained(model_name)
        self.model = BlipForConditionalGeneration.from_pretrained(model_name).to(self.device)

    def generate_caption(self, image):
        """Generate a caption for a PIL Image.
        Returns a string caption.
        """
        inputs = self.processor(images=image, return_tensors="pt").to(self.device)
        out = self.model.generate(**inputs)
        caption = self.processor.decode(out[0], skip_special_tokens=True)
        return caption
