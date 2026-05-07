# GenAI Image Captioning

This repository provides a simple Python application that generates descriptive captions for images using the BLIP (Bootstrapping Language‑Image Pre‑training) model from Hugging Face Transformers. The core functionality is wrapped in a small package under `src/` and exposed via a Gradio web UI.

## Project Structure
```
/genaiimagecaptioning
│   app.py               # Entry point: launches Gradio UI
│   requirements.txt     # Exact dependency versions
│   README.md            # This document
└─ src/
    │   __init__.py      # Package marker
    │   model.py          # Loads BLIP model and defines ImageCaptionModel
    │   engine.py         # Convenience wrapper for caption generation
```

## Installation
```bash
# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
python app.py
```
A browser window will open displaying the Gradio interface. Upload an image file (PNG, JPEG, etc.) and the model will return a generated caption.

## Implementation Details
- **Model**: `Salesforce/blip-image-captioning-base` is loaded via `transformers.BlipProcessor` and `BlipForConditionalGeneration`. The model runs on CUDA if available, otherwise falls back to CPU.
- **Image handling**: Images are loaded with Pillow and converted to RGB before processing.
- **Web UI**: Gradio provides a lightweight front‑end; the uploaded file is temporarily stored in a `temp/` directory for processing.

## License
This code is provided under the MIT License. The underlying BLIP model is subject to its own license terms as described on the Hugging Face model page.
