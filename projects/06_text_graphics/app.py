import argparse
import math
import random


CHARS = " .:-=+*#%@"


def render_plasma(width: int, height: int, t: float = 0.0) -> list[str]:
    lines: list[str] = []
    for y in range(height):
        row = []
        for x in range(width):
            v = (
                math.sin(x * 0.18 + t) * 0.5
                + math.cos(y * 0.15 - t) * 0.5
                + math.sin((x + y) * 0.10 + t) * 0.35
                + math.cos((x - y) * 0.08 - t) * 0.25
            )
            # 归一到 0..1
            v01 = (v + 1.5) / 3.0
            idx = int(max(0, min(len(CHARS) - 1, v01 * (len(CHARS) - 1))))
            row.append(CHARS[idx])
        lines.append("".join(row))
    return lines


def main() -> None:
    ap = argparse.ArgumentParser(description="ASCII text graphics generator")
    ap.add_argument("--width", type=int, default=90)
    ap.add_argument("--height", type=int, default=28)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default=None, help="If set, save to a .txt file")
    args = ap.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    t = random.random() * 10.0
    lines = render_plasma(args.width, args.height, t=t)

    text = "\n".join(lines)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"[OK] Saved: {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
