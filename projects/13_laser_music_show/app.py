import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    ap = argparse.ArgumentParser(description="Laser music show (toy scan path generator)")
    ap.add_argument("--duration", type=float, default=6.0)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default="laser_scan.png")
    ap.add_argument("--csv", type=str, default="laser_scan.csv")
    args = ap.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)

    t = np.linspace(0.0, args.duration, int(args.duration * args.fps), endpoint=False)

    # 用合成波形模拟“音乐”的节奏强度
    tempo = 2.0 + 0.3 * np.random.rand()
    amp = 0.4 + 0.6 * (0.5 + 0.5 * np.sin(2 * np.pi * tempo * t))

    # Lissajous 扫描轨迹
    fx = 2.0 + 0.4 * np.random.rand()
    fy = 3.0 + 0.4 * np.random.rand()
    x = amp * np.sin(2 * np.pi * fx * t + 0.2 * np.sin(2 * np.pi * 0.5 * t))
    y = amp * np.sin(2 * np.pi * fy * t)

    # 归一到 [-1,1]
    x = x / (np.max(np.abs(x)) + 1e-12)
    y = y / (np.max(np.abs(y)) + 1e-12)

    # 输出图
    plt.figure(figsize=(6, 6))
    plt.plot(x, y, linewidth=1.0, alpha=0.9)
    plt.axis("equal")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=160)

    # 输出 CSV：time,x,y
    with open(args.csv, "w", encoding="utf-8") as f:
        f.write("t,x,y\n")
        for ti, xi, yi in zip(t, x, y):
            f.write(f"{ti:.6f},{xi:.6f},{yi:.6f}\n")

    print(f"[OK] Saved: {args.output}, {args.csv}")


if __name__ == "__main__":
    main()
