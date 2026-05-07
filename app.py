import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "src")))

import gradio as gr
from src.engine import caption_image

def generate_caption(image_path):
    # image_path is a file path string provided by Gradio
    return caption_image(image_path)

iface = gr.Interface(
    fn=generate_caption,
    inputs=gr.components.Image(type="filepath", label="Upload Image"),
    outputs=gr.components.Textbox(label="Caption"),
    title="GenAI Image Captioning",
    description="Upload an image and get an AI‑generated caption using BLIP.",
    flagging_mode='never',
)

if __name__ == "__main__":
    iface.launch(share=True, inbrowser=False)
