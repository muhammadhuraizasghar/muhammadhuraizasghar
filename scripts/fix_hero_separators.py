"""Replace the literal '?' separators baked into profile/hero.png with dots.

The middle-dot glyph used for the role/location separators was rendered as
'?' when the hero was generated. This patches only those four glyphs,
preserving the portrait and layout. Coordinates are relative to the image
so the fix works at any export size.
"""
from pathlib import Path
from PIL import Image, ImageDraw

HERO = Path(__file__).resolve().parent.parent / "profile" / "hero.png"
GLYPHS = [
    (0.5475, 0.505, 0.008, 0.030),
    (0.6850, 0.505, 0.008, 0.030),
    (0.4200, 0.771, 0.007, 0.026),
    (0.5240, 0.771, 0.007, 0.026),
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
