"""
DeepShield AI – File Helpers (Image-only: JPG / PNG)
"""
import os
import uuid

ALLOWED_IMAGE = {"jpg", "jpeg", "png"}
ALLOWED_ALL   = ALLOWED_IMAGE


def get_extension(filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def get_media_type(filename: str) -> str | None:
    ext = get_extension(filename)
    if ext in ALLOWED_IMAGE:
        return "image"
    return None


def is_allowed(filename: str) -> bool:
    return get_extension(filename) in ALLOWED_ALL


def save_temp_file(file_storage, upload_folder: str) -> tuple[str, str]:
    """Save uploaded file with unique name. Returns (saved_path, unique_filename)."""
    ext      = get_extension(file_storage.filename)
    unique   = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(upload_folder, unique)
    file_storage.save(filepath)
    return filepath, unique


def cleanup_file(filepath: str):
    """Remove a file if it exists."""
    try:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)
    except Exception:
        pass
