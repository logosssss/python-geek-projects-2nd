import argparse
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def clamp_norm(v: np.ndarray, max_norm: float) -> np.ndarray:
    norm = np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12
    scale = np.minimum(1.0, max_norm / norm)
    return v * scale


def main() -> None:
    ap = argparse.ArgumentParser(description="Boids (group behavior) 2D simulation")
    ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--steps", type=int, default=240)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--output", type=str, default="boids.png")
    ap.add_argument("--dpi", type=int, default=160)
    args = ap.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)

    n = args.n
    pos = np.random.uniform(-1, 1, size=(n, 2))
    vel = np.random.uniform(-0.01, 0.01, size=(n, 2))

    # 行为超参数（简化版）
    sep_radius = 0.10
    align_radius = 0.25
    coh_radius = 0.30

    w_sep = 1.6
    w_align = 1.0
    w_coh = 1.1

    v_max = 0.06
    v_min = 0.005

    for _ in range(max(0, args.steps)):
        new_vel = vel.copy()
        for i in range(n):
            diff = pos - pos[i]
            dist2 = (diff[:, 0] ** 2 + diff[:, 1] ** 2)
            # 排除自身（dist2=0）
            mask_sep = (dist2 > 1e-12) & (dist2 < sep_radius ** 2)
            mask_align = (dist2 > 1e-12) & (dist2 < align_radius ** 2)
            mask_coh = (dist2 > 1e-12) & (dist2 < coh_radius ** 2)

            steer_sep = np.array([0.0, 0.0])
            steer_align = np.array([0.0, 0.0])
            steer_coh = np.array([0.0, 0.0])

            if mask_sep.any():
                # 分离：向远离方向加速度
                steer_sep = (-diff[mask_sep]).mean(axis=0)
            if mask_align.any():
                # 对齐：朝平均速度方向
                steer_align = vel[mask_align].mean(axis=0) - vel[i]
            if mask_coh.any():
                # 聚合：朝邻居中心靠近
                center = pos[mask_coh].mean(axis=0)
                steer_coh = (center - pos[i])

            a = w_sep * steer_sep + w_align * steer_align + w_coh * steer_coh
            new_vel[i] = vel[i] + a

        # 速度限制 + 位置更新
        vel = clamp_norm(new_vel, v_max)
        speed = np.linalg.norm(vel, axis=1, keepdims=True) + 1e-12
        # 防止速度过小
        vel = np.where(speed < v_min, vel * (v_min / speed), vel)
        pos = pos + vel

        # 边界回弹
        for d in range(2):
            over = pos[:, d] > 1.2
            under = pos[:, d] < -1.2
            vel[over, d] *= -1
            vel[under, d] *= -1
            pos[over, d] = 1.2
            pos[under, d] = -1.2

    plt.figure(figsize=(7, 7))
    plt.scatter(pos[:, 0], pos[:, 1], s=12, alpha=0.9)
    plt.axis("equal")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output} (n={n})")


if __name__ == "__main__":
    main()
