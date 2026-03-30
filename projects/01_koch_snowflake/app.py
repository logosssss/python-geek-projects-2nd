import argparse
import math
from dataclasses import dataclass

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class Pt:
    x: float
    y: float

def _rot60(dx: float, dy: float) -> tuple[float, float]:
    # 将向量绕原点旋转 +60 度
    ang = math.pi / 3
    cos_a = math.cos(ang)
    sin_a = math.sin(ang)
    return (dx * cos_a - dy * sin_a, dx * sin_a + dy * cos_a)


def koch_segment(p1: Pt, p2: Pt, depth: int) -> list[tuple[Pt, Pt]]:
    if depth <= 0:
        return [(p1, p2)]

    # 将线段按 1/3、1/3、1/3 切分
    dx = (p2.x - p1.x) / 3.0
    dy = (p2.y - p1.y) / 3.0
    a = Pt(p1.x, p1.y)
    b = Pt(p1.x + dx, p1.y + dy)
    d = Pt(p1.x + 2 * dx, p1.y + 2 * dy)
    e = Pt(p2.x, p2.y)

    # 构造顶点 c：从 b->d 的中点向外旋转 60 度
    vx = d.x - b.x
    vy = d.y - b.y
    rx, ry = _rot60(vx, vy)
    c = Pt(b.x + rx, b.y + ry)

    segs: list[tuple[Pt, Pt]] = []
    segs.extend(koch_segment(a, b, depth - 1))
    segs.extend(koch_segment(b, c, depth - 1))
    segs.extend(koch_segment(c, d, depth - 1))
    segs.extend(koch_segment(d, e, depth - 1))
    return segs


def snowflake(iterations: int) -> list[tuple[Pt, Pt]]:
    # 从正三角形开始
    s = 1.0
    p1 = Pt(0.0, 0.0)
    p2 = Pt(s, 0.0)
    p3 = Pt(s / 2.0, (math.sqrt(3) / 2.0) * s)
    segs = []
    segs.extend(koch_segment(p1, p2, iterations))
    segs.extend(koch_segment(p2, p3, iterations))
    segs.extend(koch_segment(p3, p1, iterations))
    return segs


def main() -> None:
    ap = argparse.ArgumentParser(description="Koch snowflake (fractal) generator")
    ap.add_argument("--iterations", type=int, default=4, help="Recursion depth")
    ap.add_argument("--output", type=str, default="koch_snowflake.png", help="Output PNG path")
    ap.add_argument("--dpi", type=int, default=160, help="PNG DPI")
    args = ap.parse_args()

    iterations = max(0, args.iterations)
    segs = snowflake(iterations)

    xs = []
    ys = []
    for a, b in segs:
        xs.extend([a.x, b.x])
        ys.extend([a.y, b.y])

    plt.figure(figsize=(7, 7))
    plt.plot(xs, ys, linewidth=0.8)
    plt.gca().set_aspect("equal", adjustable="box")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output} (segments={len(segs)})")


if __name__ == "__main__":
    main()
