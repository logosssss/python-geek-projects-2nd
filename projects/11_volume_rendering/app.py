import argparse
import math
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def make_volume(n: int = 48) -> np.ndarray:
    # 生成一个“混合体”：中心球 + 外层弱扰动
    coords = np.linspace(-1.0, 1.0, n)
    xx, yy, zz = np.meshgrid(coords, coords, coords, indexing="ij")
    r2 = xx * xx + yy * yy + zz * zz
    sigma = 0.55
    vol = np.exp(-r2 / (2.0 * sigma * sigma))

    # 再叠加一个偏移球体，让效果更有层次
    vol += 0.7 * np.exp(-((xx + 0.35) ** 2 + (yy - 0.15) ** 2 + (zz) ** 2) / (2.0 * 0.22 ** 2))
    vol = np.clip(vol, 0.0, 1.0)
    return vol.astype(np.float32)


def render(volume: np.ndarray, img_w: int, img_h: int, density: float = 5.0) -> np.ndarray:
    n = volume.shape[0]
    # 像素映射到体坐标 [-1,1]
    xs = np.linspace(-1.0, 1.0, img_w)
    ys = np.linspace(-1.0, 1.0, img_h)

    img = np.zeros((img_h, img_w), dtype=np.float32)
    for py, y in enumerate(ys):
        for px, x in enumerate(xs):
            # 使用最近邻索引简化
            ix = int((x + 1.0) * 0.5 * (n - 1))
            iy = int((y + 1.0) * 0.5 * (n - 1))
            ix = max(0, min(n - 1, ix))
            iy = max(0, min(n - 1, iy))

            t = 1.0  # 剩余透射率
            acc = 0.0
            # 射线从 z=-1 到 z=1，沿体数组维度 k
            for k in range(n):
                val = float(volume[ix, iy, k])
                # 把标量转为局部吸收/不透明度
                a = 1.0 - math.exp(-density * val / n)
                acc += t * a * val
                t *= (1.0 - a)
                if t < 1e-3:
                    break
            img[py, px] = acc

    # 归一化增强对比度
    img = img / (img.max() + 1e-12)
    return img


def main() -> None:
    ap = argparse.ArgumentParser(description="Toy volume rendering (ray marching + front-to-back compositing)")
    ap.add_argument("--volume-size", type=int, default=48)
    ap.add_argument("--img-w", type=int, default=140)
    ap.add_argument("--img-h", type=int, default=90)
    ap.add_argument("--density", type=float, default=6.0)
    ap.add_argument("--output", type=str, default="volume_render.png")
    ap.add_argument("--dpi", type=int, default=160)
    args = ap.parse_args()

    vol = make_volume(n=max(8, args.volume_size))
    img = render(vol, img_w=args.img_w, img_h=args.img_h, density=args.density)

    plt.figure(figsize=(8, 5))
    plt.imshow(img, cmap="gray", origin="lower")
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.savefig(args.output, dpi=args.dpi)
    print(f"[OK] Saved: {args.output}")


if __name__ == "__main__":
    main()
