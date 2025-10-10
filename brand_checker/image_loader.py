from pathlib import Path
from typing import List
from PIL import Image
from .exceptions import ImageLoadError
from .config import Settings

def collect_images(root: str) -> List[Path]:
    p = Path(root)
    if not p.exists():
        raise ImageLoadError(f" Images directory not found: {root}")
    files = [f for f in p.rglob("*") if f.suffix.lower() in Settings.SUPPORTED_EXT]
    return sorted(files)

def load_image(path: Path) -> Image.Image:
    try:
        return Image.open(path).convert("RGB") # using "BGR" here is more efficient for models
    except Exception as e:
        raise ImageLoadError(f"failed to load image {path}: {e}")
