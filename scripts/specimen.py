from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "dist" / "IosevkaAtium" / "TTF-Unhinted"
OUT = ROOT / "images" / "specimen.png"

BG = "#1e1e24"
FG = "#e8e6e3"
DIM = "#8a8a99"
ACCENT = "#d4a35c"
FEATURES = ["TXTR"]

SIZE = 36
LINE = int(SIZE * 1.45)
MARGIN = 48
GUTTER = 64

SAMPLE = [
    "abcdefghijklmnopqrstuvwxyz",
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "0123456789  Il1| O0Q gq rn",
    "{}[]() & @ % -> => >>= /= <-",
    "fn quick(x) { return y * 2; }",
]
WEIGHT_SAMPLE = "Iosevka Atium -> 0123"

WIDTHS = [("Normal", ""), ("SemiCondensed", "SemiCondensed")]
WEIGHTS = ["ExtraLight", "Regular", "Bold"]


def font(width, weight="Regular", italic=False, size=SIZE):
    style = width + (weight if weight != "Regular" else "") + ("Italic" if italic else "")
    return ImageFont.truetype(str(FONT_DIR / f"IosevkaAtium-{style or 'Regular'}.ttf"), size)


def text_width(draw, lines, f):
    return max(draw.textlength(line, font=f) for line in lines)


def main():
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    label = font("", size=20)
    col = int(text_width(probe, SAMPLE, font("")))
    width = MARGIN * 2 + col * 2 + GUTTER
    section = 40 + len(SAMPLE) * LINE + 36
    weights_h = 40 + len(WEIGHTS) * LINE
    height = MARGIN * 2 + len(WIDTHS) * section + weights_h

    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)
    y = MARGIN

    for title, w in WIDTHS:
        for i, italic in enumerate((False, True)):
            x = MARGIN + i * (col + GUTTER)
            draw.text((x, y), f"{title} {'Italic' if italic else 'Upright'}", fill=ACCENT, font=label)
            f = font(w, italic=italic)
            for j, line in enumerate(SAMPLE):
                draw.text((x, y + 40 + j * LINE), line, fill=FG, font=f, features=FEATURES)
        y += section

    draw.text((MARGIN, y), "Weights", fill=ACCENT, font=label)
    for j, weight in enumerate(WEIGHTS):
        for i, italic in enumerate((False, True)):
            x = MARGIN + i * (col + GUTTER)
            draw.text((x, y + 40 + j * LINE), WEIGHT_SAMPLE, fill=FG, font=font("", weight, italic), features=FEATURES)
        right = MARGIN + col - draw.textlength(weight, font=label)
        draw.text((right, y + 48 + j * LINE), weight, fill=DIM, font=label)

    OUT.parent.mkdir(exist_ok=True)
    img.save(OUT, optimize=True)
    print(OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
