"""Copies the project screenshots into site/img, cropped to the part worth showing.

Needs Pillow and the project folders next to this one. Run: python scripts/make_images.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent.parent
# name: (screenshot, crop box or None for the whole picture)
SHOTS = {
    "docuchat-site": ("docuchat/docs/widget-offline.jpg", None),
    "docuchat": ("docuchat/docs/admin.jpg", None),
    "bookeasy": ("bookeasy/docs/booking.jpg", None),
    "invoiceai": ("invoiceai/docs/checks.jpg", (40, 40, 690, 505)),
    "pricewatch": ("pricewatch/docs/product.jpg", (0, 0, 710, 510)),
    "insightboard": ("insightboard/docs/forecast.jpg", (70, 60, 1130, 908)),
    "shopstack": ("shopstack/docs/dashboard.png", (0, 50, 1385, 890)),
}


def main():
    for name, (source, box) in SHOTS.items():
        image = Image.open(HERE.parent / source).convert("RGB")
        if box:
            image = image.crop(box)
        out = HERE / "site" / "img" / f"{name}.webp"
        image.save(out, quality=86, method=6)
        print(f"{out.name}: {image.width}x{image.height}, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
