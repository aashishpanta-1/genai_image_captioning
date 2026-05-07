# GenAI Image Captioning

An AI-powered web application that generates descriptive captions for images using the **BLIP (Bootstrapping Language-Image Pre-training)** model. Built with **PyTorch**, **Hugging Face Transformers**, and **Gradio**.

---

## Features

- **Automated Captioning:** Uses a pre-trained BLIP model to analyze and describe image context.
- **Modern Web UI:** Interactive interface built with Gradio 5.x.
- **Environment Management:** Optimized for Windows using Conda for stable dependency handling.

---

## Getting Started

### 1. Prerequisites

- Miniconda or Anaconda installed
- Python 3.11 recommended for compatibility with AI libraries

---

### 2. Installation

Clone the repository and set up the environment:

```bash
# Clone the repository
git clone https://github.com/aashishpanta-1/genai_image_captioning.git

# Move into the project directory
cd genai_image_captioning

# Create Conda environment
conda create -n genai-caption python=3.11 -y

# Activate environment
conda activate genai-caption

# Install dependencies
conda install -c conda-forge pillow -y
pip install torch torchvision transformers gradio

# Run the application
python app.py
```

After launching, open the local URL displayed in the terminal:

```plaintext
http://127.0.0.1:7860
```

---

## Technical Stack

| Component | Technology |
|---|---|
| Model | Salesforce/blip-image-captioning-base |
| Framework | PyTorch |
| Transformers Library | Hugging Face Transformers |
| UI Framework | Gradio |
| Environment Management | Conda / pip |

---

## Project Structure

```plaintext
genai_image_captioning/
├── src/
│   ├── engine.py        # Caption generation and image processing logic
│   └── model.py         # Model loading and initialization
├── app.py               # Main Gradio application
├── requirements.txt     # Python dependencies
└── .gitignore           # Ignored files and directories
```

---

## How It Works

1. User uploads an image through the Gradio interface.
2. The BLIP model processes the image using a vision-language transformer architecture.
3. The model generates a natural language caption describing the image.
4. The generated caption is displayed instantly on the web interface.

---

## Troubleshooting

### Torch Serialization Error

If you encounter a `ValueError` related to `torch.load`, upgrade PyTorch:

```bash
pip install --upgrade torch
```

Ensure you are using **torch >= 2.6**.

---

### Conda Terms of Service

If Conda blocks package downloads, run:

```bash
conda tos accept
```

---

### Module Import Errors

Always run the application from the project root directory:

```bash
python app.py
```

---

### Slow Performance

For better performance:
- Install CUDA-enabled PyTorch if you have an NVIDIA GPU
- Ensure GPU drivers are properly configured

PyTorch installation guide:
https://pytorch.org/get-started/locally/

---

## Future Improvements

- Support for multiple caption styles
- Beam search optimization for better captions
- Image tagging integration
- Deployment using Hugging Face Spaces or Docker
- Fine-tuning on custom datasets

---

## Author

### Aashish Panta
Final Year BSc. CSIT Student  
Patan Multiple Campus, Tribhuvan University

---

## License

This project is developed for educational and portfolio purposes.
