"""
DeepShield AI – Detection Ensemble (image only)
"""
import logging
from .image_detector import detect_image

logger = logging.getLogger(__name__)


def run_detection(filepath: str, media_type: str, original_name: str = None) -> dict:
    """
    Run image deepfake detection.
    Only 'image' media type is supported (JPG / PNG).
    """
    if media_type != "image":
        raise ValueError(f"Unsupported media type: {media_type}. Only images (JPG/PNG) are supported.")

    result = detect_image(filepath, original_name=original_name)
    result.setdefault("verdict",    "REAL")
    result.setdefault("confidence", 50.0)
    result.setdefault("analysis",   {})
    result.setdefault("summary",    {})
    return result
