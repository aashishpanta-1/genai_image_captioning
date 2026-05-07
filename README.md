# GenAI Image Captioning

An AI-powered web application that generates descriptive captions for images using the **BLIP (Bootstrapping Language-Image Pre-training)** model. Built with **PyTorch**, **Hugging Face Transformers**, and **Gradio**.

---

## Features
* **Automated Captioning:** Uses a pre-trained BLIP model to analyze and describe image context.
* **Modern Web UI:** Interactive interface built with Gradio 5.x.
* **Environment Management:** Optimized for Windows using Conda for stable dependency handling.

---

## Getting Started

### 1. Prerequisites
* Miniconda or Anaconda installed.
* Python 3.11 is recommended for stability with current AI libraries.

### 2. Installation
Clone the repository and set up the environment:

```bash
# Clone the project
git clone [https://github.com/aashishpanta-1/genai_image_captioning.git](https://github.com/aashishpanta-1/genai_image_captioning.git)
cd genai_image_captioning

# Create Conda Environment
conda create -n genai-caption python=3.11 -y
conda activate genai-caption

# Install dependencies
conda install -c conda-forge pillow -y
pip install torch torchvision transformers gradio

# Run the application
python app.py
``` 

Once initialized, the local URL will be displayed in the terminal: `http://127.0.0.1:7860`

---

## Technical Stack
* **Model:** Salesforce/blip-image-captioning-base
* **Framework:** PyTorch
* **UI Library:** Gradio
* **Package Manager:** Conda / pip

---

## Project Structure
```plaintext
genaiimagecaptioning/
├── src/
│   ├── engine.py     # Image processing and caption generation logic
│   └── model.py      # Model architecture and weights initialization
├── app.py            # Main application entry point and UI configuration
├── requirements.txt  # List of Python dependencies
└── .gitignore        # Files and directories excluded from version control


---

## Troubleshooting
* **Security Patch:** If you encounter a `ValueError` regarding `torch.load`, ensure you have upgraded to `torch >= 2.6`.
* **Conda Terms:** If package downloads are blocked, run `conda tos accept` to agree to the terms of service.
* **Pathing:** Run the application from the root directory to ensure the `src` module is properly mapped to the Python path.
* **Device Mapping:** If the application runs slowly, ensure your Conda environment has access to your GPU (if available) by installing the appropriate CUDA toolkit version of PyTorch.

---

## Author
**Aashish Panta** Final Year BSc. CSIT Student  
Patan Multiple Campus, Tribhuwan University
