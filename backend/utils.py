# utils.py
import os
from pathlib import Path
from PIL import Image
import io

BASE_DIR = Path(__file__).resolve().parent
FACES_DIR = BASE_DIR / "faces"
FACES_DIR.mkdir(parents=True, exist_ok=True)

def sanitize_name(name: str) -> str:
    safe = "".join(c if c.isalnum() or c in (" ", "_", "-") else "_" for c in name).strip()
    return safe.replace(" ", "_")

def save_image_bytes(emp_id: str, name: str, image_bytes: bytes) -> str:
    """
    Save raw image bytes to faces/<sanitized_name>/<emp_id>.jpg
    Returns the path (string)
    """
    safe_name = sanitize_name(name)
    folder = FACES_DIR / safe_name
    folder.mkdir(parents=True, exist_ok=True)
    save_path = folder / f"{emp_id}.jpg"
    with open(save_path, "wb") as f:
        f.write(image_bytes)
    return str(save_path)

def save_uploadfile_to_path(upload_file, save_path: str):
    """
    If using FastAPI UploadFile, this saves it.
    """
    content = upload_file.file.read()
    with open(save_path, "wb") as f:
        f.write(content)
    return save_path
