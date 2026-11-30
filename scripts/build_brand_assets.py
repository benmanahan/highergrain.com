from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "assets" / "images"


def trim_transparency(image: Image.Image) -> Image.Image:
    bounds = image.getchannel("A").getbbox()
    return image.crop(bounds) if bounds else image


def contain(image: Image.Image, width: int, height: int) -> Image.Image:
    result = image.copy()
    result.thumbnail((width, height), Image.Resampling.LANCZOS)
    return result


logo = trim_transparency(Image.open(IMAGES / "logo-raster.png").convert("RGBA"))
mascot = trim_transparency(Image.open(IMAGES / "mascot-raster.png").convert("RGBA"))

# The favicon crops the sunrise and mountains from the supplied logo.
mark = logo.crop((0, 0, logo.width, int(logo.height * 0.38)))
mark = contain(mark, 108, 80)
favicon = Image.new("RGBA", (128, 128), "#fff4e3")
favicon.alpha_composite(mark, ((128 - mark.width) // 2, (128 - mark.height) // 2))
favicon.save(IMAGES / "favicon.png", optimize=True)

# Social sharing image: the supplied logo and mascot on the site palette.
og = Image.new("RGB", (1200, 630), "#fff4e3")
draw = ImageDraw.Draw(og)
draw.ellipse((760, 32, 1250, 520), fill="#ffe0b3")
draw.polygon([(0, 525), (140, 490), (310, 545), (475, 505), (635, 548), (815, 500), (1000, 545), (1200, 490), (1200, 630), (0, 630)], fill="#e4edc1")
draw.polygon([(0, 565), (155, 530), (330, 580), (525, 540), (700, 585), (920, 535), (1200, 570), (1200, 630), (0, 630)], fill="#c9dba0")
logo = contain(logo, 320, 380)
mascot = contain(mascot, 560, 450)
og.paste(logo, (78, 91), logo)
og.paste(mascot, (606, 110), mascot)
out = IMAGES / "og-preview.jpg"
quality = 88
while True:
    og.save(out, "JPEG", quality=quality, optimize=True, progressive=True)
    if out.stat().st_size <= 300_000 or quality <= 70:
        break
    quality -= 4
print(f"Created {out} ({out.stat().st_size:,} bytes; quality {quality})")
