"""Replace the literal '?' separators baked into profile/hero.png with dots.

Coordinates are relative to the image and calibrated against the rendered
hero: role separators at y=0.537, location separators at x=0.405/0.499.
"""
from pathlib import Path
from PIL import Image, ImageDraw

HERO = Path(__file__).resolve().parent.parent / "profile" / "hero.png"
GLYPHS = [
    (0.5475, 0.537, 0.010, 0.035),
    (0.6880, 0.537, 0.010, 0.035),
    (0.4050, 0.771, 0.009, 0.030),
    (0.4990, 0.771, 0.009, 0.030),
]
INK = (34, 28, 26)


def main() -> None:
    image = Image.open(HERO).convert("RGB")
    width, height = image.size
    draw = ImageDraw.Draw(image)
    for x, y, half_w, half_h in GLYPHS:
        cx, cy = x * width, y * height
        box = [cx - half_w * width, cy - half_h * height, cx + half_w * width, cy + half_h * height]
        background = image.getpixel((int(cx), max(0, int(box[1]) - 4)))
        draw.rectangle(box, fill=background)
        radius = max(2.0, 0.0035 * width)
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=INK)
    image.save(HERO, optimize=True)
    print(f"Patched {len(GLYPHS)} separators in {HERO} ({width}x{height})")


if __name__ == "__main__":
    main()
