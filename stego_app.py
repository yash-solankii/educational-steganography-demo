import gradio as gr
import tempfile
import os
import uuid

# Magic marker to locate embedded data
MAGIC = b'STEGO_START_001'

def embed_fn(image_file, payload_file):
    cover_path = image_file.name
    payload_path = payload_file.name
    payload_name = os.path.basename(payload_path)
    with open(cover_path, 'rb') as f:
        img_data = f.read()
    with open(payload_path, 'rb') as f:
        payload_data = f.read()
    stego_bytes = img_data + MAGIC + payload_name.encode('utf-8') + b'\n' + payload_data
    ext = os.path.splitext(cover_path)[1]
    tmp_dir = tempfile.gettempdir()
    unique_name = f"{uuid.uuid4().hex}{ext}"
    output_path = os.path.join(tmp_dir, unique_name)
    with open(output_path, 'wb') as out:
        out.write(stego_bytes)
    return output_path

def extract_fn(stego_file):
    stego_path = stego_file.name
    with open(stego_path, 'rb') as f:
        data = f.read()
    parts = data.split(MAGIC, 1)
    if len(parts) != 2:
        return None
    rest = parts[1]
    idx = rest.find(b'\n')
    payload_name = rest[:idx].decode('utf-8')
    payload_data = rest[idx+1:]
    tmp_dir = tempfile.gettempdir()
    unique_name = f"{uuid.uuid4().hex}_{payload_name}"
    output_path = os.path.join(tmp_dir, unique_name)
    with open(output_path, 'wb') as out:
        out.write(payload_data)
    return output_path

# Build Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("## Steganography Tool 📸🔒")
    with gr.Tab("Embed"):
        img_in = gr.File(label="Cover Image", file_types=['.jpg', '.jpeg', '.png'])
        payload_in = gr.File(label="File to Hide")
        embed_btn = gr.Button("Embed")
        stego_out = gr.File(label="Download Stego Image")
        embed_btn.click(embed_fn, [img_in, payload_in], stego_out)
    with gr.Tab("Extract"):
        stego_in = gr.File(label="Stego Image")
        extract_btn = gr.Button("Extract")
        extracted_out = gr.File(label="Download Extracted File")
        extract_btn.click(extract_fn, stego_in, extracted_out)
    demo.launch()