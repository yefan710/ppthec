from __future__ import annotations

from pathlib import Path

from PIL import Image


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def safe_stem(value: str) -> str:
    cleaned = "".join(char if char.isalnum() or char in ("-", "_") else "_" for char in value.strip())
    cleaned = cleaned.strip("_")
    return cleaned or "untitled"


def collect_images(folder: Path) -> list[Path]:
    return sorted(
        path
        for path in folder.rglob("*")
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
    )


def images_to_pdf(image_paths: list[Path], output_pdf: Path) -> None:
    if not image_paths:
        raise ValueError("No images found to build source_material.pdf")

    pages: list[Image.Image] = []
    try:
        for image_path in image_paths:
            with Image.open(image_path) as image:
                page = image.convert("RGB")
                pages.append(page.copy())
        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        first, rest = pages[0], pages[1:]
        first.save(output_pdf, save_all=True, append_images=rest)
    finally:
        for page in pages:
            page.close()
