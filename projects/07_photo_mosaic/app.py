import argparse
from pathlib import Path

from PIL import Image, ImageDraw


def make_test_image(w: int = 320, h: int = 220) -> Image.Image:
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    for y in range(h):
        c = int(255 * y / max(1, h - 1))
        d.line([(0, y), (w, y)], fill=(c, 255 - c, (c * 3) % 255))
    return img


def pixelate(img: Image.Image, tile_size: int) -> Image.Image:
    if tile_size <= 0:
        tile_size = 8
    small_w = max(1, img.size[0] // tile_size)
    small_h = max(1, img.size[1] // tile_size)
    small = img.resize((small_w, small_h), resample=Image.BOX)
    out = small.resize(img.size, resample=Image.NEAREST)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Photo mosaic (simple pixelation) generator")
    ap.add_argument("--image", type=str, default=None, help="Input image path (optional)")
    ap.add_argument("--tile-size", type=int, default=10)
    ap.add_argument("--output", type=str, default="photo_mosaic.png")
    args = ap.parse_args()

    if args.image:
        img = Image.open(args.image).convert("RGB")
    else:
        img = make_test_image()

    out = pixelate(img, tile_size=args.tile_size)
    out.save(args.output)
    print(f"[OK] Saved: {args.output}")


if __name__ == "__main__":
    main()
