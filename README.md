# Stego App 📸🔒

A simple educational demo of steganography using [Gradio](https://gradio.app/).  
This app lets you **embed any file inside an image** and later extract it back.

⚠️ **Note:** This is **not secure steganography**. The file is appended to the image data and can be easily extracted if someone knows what to look for. Use it only for learning or demo purposes, not for real security.

---

## Features
- 🖼️ Hide any file inside a cover image
- 📂 Extract the hidden file back
- 🌐 Easy-to-use Gradio web interface
- ⚡ Simple, single-file project

---

## Demo

### Embed a file
1. Upload a cover image (`.jpg`, `.jpeg`, `.png`)
2. Upload the file you want to hide
3. Click **Embed** → download the stego image

### Extract a file
1. Upload the stego image
2. Click **Extract** → download the hidden file

---

## Installation

Clone the repo and install dependencies:

```bash
git clone https://github.com/yash-solankii/stego-app.git
cd stego-app
pip install -r requirements.txt
