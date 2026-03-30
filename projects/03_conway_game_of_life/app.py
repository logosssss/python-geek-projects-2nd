import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def step(grid: np.ndarray) -> np.ndarray:
    # 环绕边界：把网格看成“二维托里斯”
    neighbors = (
        np.roll(np.roll(grid, 1, axis=0), 1, axis=1)
        + np.roll(np.roll(grid, 1, axis=0), 0, axis=1)
        + np.roll(np.roll(grid, 1, axis=0), -1, axis=1)
        + np.roll(np.roll(grid, 0, axis=0), 1, axis=1)
        + np.roll(np.roll(grid, 0, axis=0), -1, axis=1)
        + np.roll(np.roll(grid, -1, axis=0), 1, axis=1)
        + np.roll(np.roll(grid, -1, axis=0), 0, axis=1)
        + np.roll(np.roll(grid, -1, axis=0), -1, axis=1)
    )
    return (neighbors == 3) | (grid & (neighbors == 2))


def main() -> None:
    ap = argparse.ArgumentParser(description="Conway's Game of Life (toroidal) renderer")
    ap.add_argument("--width", type=int, default=120)
    ap.add_argument("--height", type=int, default=60)
    ap.add_argument("--steps", type=int, default=150)
    ap.add_argument("--density", type=float, default=0.25, help="Initial alive probability")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default="life_final.png")
    ap.add_argument("--dpi", type=int, default=160)
    args = ap.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)

    grid = np.random.rand(args.height, args.width) < args.density
    grid = grid.astype(bool)

    for _ in range(max(0, args.steps)):
        grid = step(grid)

    plt.figure(figsize=(12, 6))
    plt.imshow(grid, cmap="Greens", interpolation="nearest", origin="lower")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    alive = int(grid.sum())
    print(f"[OK] Saved: {args.output} (alive={alive})")


if __name__ == "__main__":
    main()
