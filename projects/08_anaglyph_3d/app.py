import argparse
from PIL import Image, ImageDraw


def make_test_image(w: int = 420, h: int = 260) -> Image.Image:
    img = Image.new("RGB", (w, h), "black")
    d = ImageDraw.Draw(img)
    for i in range(0, w, 20):
        for j in range(0, h, 20):
            if (i // 20 + j // 20) % 2 == 0:
                d.rectangle([i, j, i + 18, j + 18], fill=(200, 200, 200))
    return img


def make_anaglyph(img: Image.Image, shift: int) -> Image.Image:
    # 左视角：向左平移 shift；右视角：向右平移 shift
    w, h = img.size
    shift = int(shift)
    left = Image.new("RGB", (w, h))
    right = Image.new("RGB", (w, h))

    left.paste(img, (max(0, -shift), 0))
    right.paste(img, (max(0, shift), 0))

    r = left.split()[0]
    g = right.split()[1]
    b = right.split()[2]
    return Image.merge("RGB", (r, g, b))


def main() -> None:
    ap = argparse.ArgumentParser(description="Naked-eye 3D anaglyph generator (red-cyan)")
    ap.add_argument("--image", type=str, default=None)
    ap.add_argument("--shift", type=int, default=6)
    ap.add_argument("--output", type=str, default="anaglyph_3d.png")
    args = ap.parse_args()

    if args.image:
        img = Image.open(args.image).convert("RGB")
    else:
        img = make_test_image()

    out = make_anaglyph(img, shift=args.shift)
    out.save(args.output)
    print(f"[OK] Saved: {args.output}")


if __name__ == "__main__":
    main()
