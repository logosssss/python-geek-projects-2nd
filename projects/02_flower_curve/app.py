import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    ap = argparse.ArgumentParser(description="Flower curve (rose curve) renderer")
    ap.add_argument("--k", type=int, default=5, help="Number of petals (for sin(k*theta))")
    ap.add_argument("--a", type=float, default=1.0, help="Radius scale")
    ap.add_argument("--samples", type=int, default=4000, help="Number of theta samples")
    ap.add_argument("--output", type=str, default="flower_curve.png", help="Output PNG path")
    ap.add_argument("--dpi", type=int, default=160, help="PNG DPI")
    args = ap.parse_args()

    k = args.k
    a = args.a
    theta = np.linspace(0.0, 2.0 * np.pi, args.samples, endpoint=True)
    r = a * np.sin(k * theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    plt.figure(figsize=(7, 7))
    plt.plot(x, y, linewidth=1.0)
    plt.gca().set_aspect("equal", adjustable="box")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output}")


if __name__ == "__main__":
    main()
