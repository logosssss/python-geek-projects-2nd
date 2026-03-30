import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401


def step(grid: np.ndarray) -> np.ndarray:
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


def torus_coords(w: int, h: int, R: float = 1.5, r: float = 0.5) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    # u 对应 i，v 对应 j
    u = np.linspace(0.0, 2.0 * np.pi, w, endpoint=False)
    v = np.linspace(0.0, 2.0 * np.pi, h, endpoint=False)
    uu, vv = np.meshgrid(u, v, indexing="xy")
    x = (R + r * np.cos(vv)) * np.cos(uu)
    y = (R + r * np.cos(vv)) * np.sin(uu)
    z = r * np.sin(vv)
    return x, y, z


def main() -> None:
    ap = argparse.ArgumentParser(description="Game of Life on a torus surface (wrap grid + 3D mapping)")
    ap.add_argument("--width", type=int, default=70)
    ap.add_argument("--height", type=int, default=35)
    ap.add_argument("--steps", type=int, default=160)
    ap.add_argument("--density", type=float, default=0.26)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default="torus_game_of_life.png")
    ap.add_argument("--dpi", type=int, default=160)
    args = ap.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)

    grid = (np.random.rand(args.height, args.width) < args.density).astype(bool)
    for _ in range(max(0, args.steps)):
        grid = step(grid)

    x, y, z = torus_coords(args.width, args.height)
    alive = grid

    ax = plt.figure(figsize=(8, 6)).add_subplot(111, projection="3d")
    ax.scatter(x[alive], y[alive], z[alive], s=10, alpha=0.9)
    ax.set_axis_off()
    ax.view_init(elev=20, azim=35)
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output} (alive={int(alive.sum())})")


if __name__ == "__main__":
    main()
