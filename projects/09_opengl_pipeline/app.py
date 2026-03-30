import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def rot_x(a: float) -> np.ndarray:
    ca = np.cos(a)
    sa = np.sin(a)
    return np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]], dtype=float)


def rot_y(a: float) -> np.ndarray:
    ca = np.cos(a)
    sa = np.sin(a)
    return np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]], dtype=float)


def project_perspective(points: np.ndarray, fov: float) -> np.ndarray:
    # points: (N,3), 输出 (N,2)
    # 简化透视投影：x' = x / (z+f), y' = y / (z+f)
    z = points[:, 2]
    z2 = z + fov
    z2 = np.where(z2 == 0, 1e-6, z2)
    x = points[:, 0] / z2
    y = points[:, 1] / z2
    return np.stack([x, y], axis=1)


def main() -> None:
    ap = argparse.ArgumentParser(description="Software OpenGL-like pipeline (rotation + projection)")
    ap.add_argument("--points", type=int, default=4000)
    ap.add_argument("--rot-x", type=float, default=25.0, help="Rotation around X in degrees")
    ap.add_argument("--rot-y", type=float, default=35.0, help="Rotation around Y in degrees")
    ap.add_argument("--fov", type=float, default=2.0, help="Perspective constant")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default="opengl_pipeline.png")
    ap.add_argument("--dpi", type=int, default=160)
    args = ap.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)

    n = args.points
    pts = np.random.uniform(-1, 1, size=(n, 3))
    pts[:, 2] = np.random.uniform(-1.2, 1.2, size=n)

    rx = math.radians(args.rot_x)
    ry = math.radians(args.rot_y)

    m = rot_y(ry) @ rot_x(rx)
    pts2 = (m @ pts.T).T
    proj = project_perspective(pts2, fov=args.fov)

    # 简单按 z 着色
    z = pts2[:, 2]
    z_norm = (z - z.min()) / (z.max() - z.min() + 1e-12)

    plt.figure(figsize=(7, 7))
    plt.scatter(proj[:, 0], proj[:, 1], c=z_norm, cmap="viridis", s=2, alpha=0.9)
    plt.gca().set_aspect("equal", adjustable="box")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output}")


if __name__ == "__main__":
    import math
    main()
