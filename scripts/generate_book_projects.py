from __future__ import annotations

import argparse
import math
import os
import random
import textwrap
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = REPO_ROOT / "projects"


CHAPTERS: list[dict[str, Any]] = [
    {
        "chapter_number": 1,
        "title": "科赫雪花",
        "project_slug": "01_koch_snowflake",
        "dependencies": ["matplotlib"],
        "app_features": [
            "递归生成分形线段",
            "把雪花绘制到 PNG 文件",
            "支持迭代次数与画布尺寸参数",
        ],
    },
    {
        "chapter_number": 2,
        "title": "繁花曲线（玫瑰曲线）",
        "project_slug": "02_flower_curve",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "使用极坐标参数曲线",
            "支持 k/a 和采样点数量",
            "输出高分辨率图像",
        ],
    },
    {
        "chapter_number": 3,
        "title": "康威生命游戏（二维）",
        "project_slug": "03_conway_game_of_life",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "随机初始化网格",
            "使用 toroidal 边界（环绕）演化",
            "把最终状态渲染为图像",
        ],
    },
    {
        "chapter_number": 4,
        "title": "Karplus-Strong：生成泛音",
        "project_slug": "04_karplus_strong",
        "dependencies": [],
        "app_features": [
            "基于延迟线的简化物理建模",
            "输出 WAV 音频文件",
            "支持频率、持续时间与衰减参数",
        ],
    },
    {
        "chapter_number": 5,
        "title": "群体行为模拟（Boids）",
        "project_slug": "05_boids_simulation",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "简化 boids：分离/对齐/聚合",
            "二维运动与速度限制",
            "输出轨迹/位置散点图",
        ],
    },
    {
        "chapter_number": 6,
        "title": "文本图形（ASCII 等值线）",
        "project_slug": "06_text_graphics",
        "dependencies": [],
        "app_features": [
            "把二维标量场映射到字符",
            "支持宽高与风格（sin/cos/plasma）",
            "支持输出到文本文件",
        ],
    },
    {
        "chapter_number": 7,
        "title": "照片马赛克（像素化）",
        "project_slug": "07_photo_mosaic",
        "dependencies": ["pillow"],
        "app_features": [
            "使用 PIL 做下采样/上采样像素化",
            "支持输入图片路径（可选）",
            "无输入时自动生成测试图",
        ],
    },
    {
        "chapter_number": 8,
        "title": "裸眼立体画（红青色差图）",
        "project_slug": "08_anaglyph_3d",
        "dependencies": ["pillow"],
        "app_features": [
            "软件生成左右视角的位移图",
            "合成红/青通道得到红青立体图",
            "支持 shift 与输出文件",
        ],
    },
    {
        "chapter_number": 9,
        "title": "理解 OpenGL（软件流水线替代）",
        "project_slug": "09_opengl_pipeline",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "用矩阵模拟旋转/透视投影",
            "把 3D 点投影到 2D 并绘图",
            "可调透视与旋转角度",
        ],
    },
    {
        "chapter_number": 10,
        "title": "圆环面上的生命游戏（环绕 + 3D 托里斯映射）",
        "project_slug": "10_torus_game_of_life",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "生命游戏使用环绕边界演化",
            "把网格映射到托里斯表面点集",
            "输出 3D 散点图到 PNG",
        ],
    },
    {
        "chapter_number": 11,
        "title": "体渲染（简化射线合成）",
        "project_slug": "11_volume_rendering",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "生成 3D 标量体（球体/混合体）",
            "对每个像素做简化射线步进合成",
            "输出灰度渲染结果图",
        ],
    },
    {
        "chapter_number": 12,
        "title": "树莓派 Pico：Karplus-Strong（固定点风格）",
        "project_slug": "12_pico_karplus_strong",
        "dependencies": [],
        "app_features": [
            "延迟线生成与固定点量化模拟",
            "输出 WAV 与 CSV（可选）",
            "支持频率/持续时间/量化位数",
        ],
    },
    {
        "chapter_number": 13,
        "title": "树莓派激光音乐秀（软件生成扫描轨迹）",
        "project_slug": "13_laser_music_show",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "用合成波形替代真实音频/滤波",
            "生成激光 XY 扫描路径",
            "输出轨迹图与 CSV 帧",
        ],
    },
    {
        "chapter_number": 14,
        "title": "物联网花园（传感器模拟 + 控制策略）",
        "project_slug": "14_iot_garden",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "模拟土壤湿度/温度随时间变化",
            "简单阈值浇水控制策略",
            "输出时间序列图与 CSV",
        ],
    },
    {
        "chapter_number": 15,
        "title": "树莓派音频机器学习（玩具分类器）",
        "project_slug": "15_audio_ml_toy_classifier",
        "dependencies": ["numpy", "matplotlib"],
        "app_features": [
            "合成音频数据集（不同频率类别）",
            "用 FFT 特征 + 最近均值分类",
            "输出准确率与可视化结果",
        ],
    },
]


def _indent_bullets(lines: list[str], prefix: str = "- ") -> str:
    return "\n".join(prefix + line for line in lines)


def render_readme(ch: dict[str, Any]) -> str:
    deps = ch["dependencies"]
    dep_line = ", ".join("`" + d + "`" for d in deps) if deps else "（标准库，无需第三方）"

    example_run = f"python .\\projects\\{ch['project_slug']}\\app.py"
    if ch["chapter_number"] in (1, 2, 3, 5, 9, 10, 11, 13, 14):
        example_run += f" --output \"output.png\""
    if ch["chapter_number"] in (4, 12):
        example_run += f" --output \"output.wav\""
    if ch["chapter_number"] in (7, 8):
        example_run += " --image \"path/to/your.jpg\""

    features_md = _indent_bullets(ch["app_features"])

    return textwrap.dedent(
        f"""\
        # 项目 {ch['chapter_number']:02d}：{ch['title']}

        本项目是《Python极客项目编程（第2版）》对应章节的可运行近似实现（用于练习与理解核心思路）。

        ## 依赖
        - 最小依赖：{dep_line}

        ## 需求
        实现并运行本章节主题的一个可执行示例。

        ## 核心思路
        {features_md}

        ## 运行方式
        1. 先创建虚拟环境（工程根目录执行）：
        ```powershell
        .\\scripts\\setup_venv.ps1
        ```

        2. 安装本章依赖：
        ```powershell
        pip install -r .\\projects\\{ch['project_slug']}\\requirements.txt
        ```

        3. 运行本章项目：
        ```powershell
        {example_run}
        ```

        ## 可扩展点
        - 把当前实现封装成类/模块，并加入单元测试
        - 为关键参数（步数/分辨率/采样策略）增加更丰富的命令行选项
        - 针对输出结果做动画或进一步分析（例如导出 CSV、统计指标等）

        ## 常见问题
        - 如果你在 Windows 上遇到第三方库兼容问题：尝试使用 Python 3.12（根目录 README 已说明）
        - 图像类章节默认走 `--output` 保存到文件，避免需要 GUI
        """
    ).strip() + "\n"


def render_app_py(ch: dict[str, Any]) -> str:
    n = ch["chapter_number"]
    slug = ch["project_slug"]

    # 注意：这里按章节分别生成独立可运行脚本。
    if n == 1:
        return textwrap.dedent(
            f"""\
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
                print(f"[OK] Saved: {{args.output}} (segments={{len(segs)}})")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 2:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 3:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 4:
        return textwrap.dedent(
            """\
            import argparse
            import math
            import random
            import wave
            import struct


            def generate_karplus_strong(
                frequency: float,
                duration: float,
                decay: float,
                sample_rate: int,
                seed: int | None = None,
            ) -> list[float]:
                if seed is not None:
                    random.seed(seed)

                n_samples = int(duration * sample_rate)
                if frequency <= 0:
                    raise ValueError("frequency must be > 0")

                # 延迟线长度（整数）
                buf_len = max(2, int(sample_rate / frequency))
                buf = [random.uniform(-0.5, 0.5) for _ in range(buf_len)]

                out: list[float] = []
                idx = 0
                for _ in range(n_samples):
                    first = buf[idx]
                    second = buf[(idx + 1) % buf_len]
                    new_sample = decay * 0.5 * (first + second)
                    buf[idx] = new_sample
                    out.append(first)
                    idx = (idx + 1) % buf_len

                return out


            def write_wav(samples: list[float], sample_rate: int, output: str) -> None:
                # 归一化到 int16 范围
                peak = max(1e-9, max(abs(s) for s in samples))
                scale = 0.95 * 32767 / peak
                pcm = [int(max(-32768, min(32767, s * scale))) for s in samples]

                with wave.open(output, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)  # 16-bit
                    wf.setframerate(sample_rate)
                    wf.writeframes(struct.pack("<" + "h" * len(pcm), *pcm))


            def main() -> None:
                ap = argparse.ArgumentParser(description="Karplus-Strong wav generator (toy physical model)")
                ap.add_argument("--frequency", type=float, default=440.0)
                ap.add_argument("--duration", type=float, default=1.2)
                ap.add_argument("--decay", type=float, default=0.996, help="Decay factor per step")
                ap.add_argument("--sample-rate", type=int, default=44100)
                ap.add_argument("--seed", type=int, default=None)
                ap.add_argument("--output", type=str, default="karplus_strong.wav")
                args = ap.parse_args()

                samples = generate_karplus_strong(
                    frequency=args.frequency,
                    duration=args.duration,
                    decay=args.decay,
                    sample_rate=args.sample_rate,
                    seed=args.seed,
                )
                write_wav(samples, args.sample_rate, args.output)
                print(f"[OK] Saved: {args.output} (samples={len(samples)})")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 5:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 6:
        return textwrap.dedent(
            """\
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

                text = "\\n".join(lines)
                if args.output:
                    with open(args.output, "w", encoding="utf-8") as f:
                        f.write(text + "\\n")
                    print(f"[OK] Saved: {args.output}")
                else:
                    print(text)


            if __name__ == "__main__":
                main()
            """
        )

    if n == 7:
        return textwrap.dedent(
            """\
            import argparse
            from pathlib import Path

            from PIL import Image, ImageDraw


            def make_test_image(w: int = 320, h: int = 220) -> Image.Image:
                img = Image.new("RGB", (w, h), "white")
                d = ImageDraw.Draw(img)
                for y in range(h):
                    c = int(255 * y / max(1, h - 1))
                    d.line([(0, y), (w, y)], fill=(c, 255 - c, (c * 3) % 255))
                return img


            def pixelate(img: Image.Image, tile_size: int) -> Image.Image:
                if tile_size <= 0:
                    tile_size = 8
                small_w = max(1, img.size[0] // tile_size)
                small_h = max(1, img.size[1] // tile_size)
                small = img.resize((small_w, small_h), resample=Image.BOX)
                out = small.resize(img.size, resample=Image.NEAREST)
                return out


            def main() -> None:
                ap = argparse.ArgumentParser(description="Photo mosaic (simple pixelation) generator")
                ap.add_argument("--image", type=str, default=None, help="Input image path (optional)")
                ap.add_argument("--tile-size", type=int, default=10)
                ap.add_argument("--output", type=str, default="photo_mosaic.png")
                args = ap.parse_args()

                if args.image:
                    img = Image.open(args.image).convert("RGB")
                else:
                    img = make_test_image()

                out = pixelate(img, tile_size=args.tile_size)
                out.save(args.output)
                print(f"[OK] Saved: {args.output}")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 8:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 9:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 10:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 11:
        return textwrap.dedent(
            """\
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
            """
        )

    if n == 12:
        return textwrap.dedent(
            """\
            import argparse
            import random
            import wave
            import struct
            from typing import Optional


            def quantize_sample(x: float, bits: int) -> int:
                # 将 [-1,1] 映射到有符号整数范围
                bits = max(2, int(bits))
                max_i = (1 << (bits - 1)) - 1
                y = int(round(x * max_i))
                y = max(-max_i - 1, min(max_i, y))
                return y


            def generate_pico_karplus_strong(
                frequency: float,
                duration: float,
                decay: float,
                sample_rate: int,
                q_bits: int,
                seed: Optional[int],
            ) -> tuple[list[int], int]:
                if seed is not None:
                    random.seed(seed)
                if frequency <= 0:
                    raise ValueError("frequency must be > 0")

                n_samples = int(duration * sample_rate)
                buf_len = max(2, int(sample_rate / frequency))

                buf = [random.uniform(-0.5, 0.5) for _ in range(buf_len)]
                buf_q = [quantize_sample(v, q_bits) for v in buf]

                out: list[int] = []
                idx = 0
                for _ in range(n_samples):
                    first = buf_q[idx]
                    second = buf_q[(idx + 1) % buf_len]
                    # 固定点近似：平均后衰减，再量化
                    new_f = (first + second) * 0.5 * decay
                    # 把 new_f 限制到 [-1,1] 的“相对”空间（这里做一个简单缩放）
                    # 由于我们直接在整数域上工作，这里简单当作整数域衰减即可：
                    new_i = int(round(new_f))
                    buf_q[idx] = quantize_sample(new_i / max(1, (1 << (q_bits - 1)) - 1), q_bits)
                    out.append(first)
                    idx = (idx + 1) % buf_len

                return out, q_bits


            def write_wav_int16(samples: list[int], sample_rate: int, output: str) -> None:
                # samples 目前来自“固定点量化域”，把它当作 int16 的源（做简单缩放）
                if not samples:
                    raise ValueError("Empty samples")
                peak = max(1, max(abs(s) for s in samples))
                scale = 0.95 * 32767 / peak
                pcm = [int(max(-32768, min(32767, s * scale))) for s in samples]

                with wave.open(output, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(sample_rate)
                    wf.writeframes(struct.pack("<" + "h" * len(pcm), *pcm))


            def write_csv(samples: list[int], output: str) -> None:
                with open(output, "w", encoding="utf-8") as f:
                    f.write("i,sample\\n")
                    for i, s in enumerate(samples):
                        f.write(f"{i},{s}\\n")


            def main() -> None:
                ap = argparse.ArgumentParser(description="Pico-flavored Karplus-Strong (fixed-point toy) generator")
                ap.add_argument("--frequency", type=float, default=523.25)  # C5
                ap.add_argument("--duration", type=float, default=1.5)
                ap.add_argument("--decay", type=float, default=0.996)
                ap.add_argument("--sample-rate", type=int, default=44100)
                ap.add_argument("--q-bits", type=int, default=8, help="Quantization bits (e.g. 8-bit)")
                ap.add_argument("--seed", type=int, default=None)
                ap.add_argument("--output", type=str, default="pico_karplus_strong.wav")
                ap.add_argument("--csv", type=str, default=None, help="Optional CSV output path")
                args = ap.parse_args()

                samples, _ = generate_pico_karplus_strong(
                    frequency=args.frequency,
                    duration=args.duration,
                    decay=args.decay,
                    sample_rate=args.sample_rate,
                    q_bits=args.q_bits,
                    seed=args.seed,
                )

                write_wav_int16(samples, args.sample_rate, args.output)
                if args.csv:
                    write_csv(samples, args.csv)

                print(f"[OK] Saved: {args.output} (samples={len(samples)})")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 13:
        return textwrap.dedent(
            """\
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
                    f.write("t,x,y\\n")
                    for ti, xi, yi in zip(t, x, y):
                        f.write(f"{ti:.6f},{xi:.6f},{yi:.6f}\\n")

                print(f"[OK] Saved: {args.output}, {args.csv}")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 14:
        return textwrap.dedent(
            """\
            import argparse
            import csv
            import numpy as np

            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt


            def main() -> None:
                ap = argparse.ArgumentParser(description="IoT garden (sensor simulation + watering control toy)")
                ap.add_argument("--days", type=int, default=7)
                ap.add_argument("--step-minutes", type=int, default=60, help="Simulation step in minutes")
                ap.add_argument("--threshold", type=float, default=0.40, help="Water when soil_moisture < threshold")
                ap.add_argument("--seed", type=int, default=None)
                ap.add_argument("--output", type=str, default="iot_garden.png")
                ap.add_argument("--csv", type=str, default="iot_garden.csv")
                args = ap.parse_args()

                if args.seed is not None:
                    np.random.seed(args.seed)

                total_steps = int(args.days * 24 * 60 / args.step_minutes) if args.step_minutes else 24 * args.days

                # 状态：土壤湿度（0..1）、温度（°C）
                moisture = 0.65
                temp_base = 22.0
                moisture_series = []
                temp_series = []
                water_series = []

                for i in range(total_steps):
                    # 温度随时间轻微波动
                    temp = temp_base + 4.0 * np.sin(2 * np.pi * i / max(1, total_steps)) + np.random.normal(0, 0.4)
                    # 湿度缓慢蒸发；温度越高蒸发越快
                    evap = (0.002 + 0.001 * max(0.0, temp - 20) / 10.0)
                    moisture = moisture - evap

                    watered = False
                    if moisture < args.threshold:
                        # 浇水：瞬时补充一些
                        moisture = min(1.0, moisture + 0.22 + 0.05 * np.random.rand())
                        watered = True
                    # 流程中加入噪声
                    moisture = float(np.clip(moisture + np.random.normal(0, 0.01), 0.0, 1.0))

                    moisture_series.append(moisture)
                    temp_series.append(float(temp))
                    water_series.append(1 if watered else 0)

                # 时间轴（天）
                dt_days = args.step_minutes / (24.0 * 60.0)
                t_days = np.arange(total_steps) * dt_days

                # 图
                fig, ax1 = plt.subplots(figsize=(10, 5))
                ax1.plot(t_days, moisture_series, label="soil_moisture", color="tab:green")
                ax1.axhline(args.threshold, linestyle="--", color="tab:green", alpha=0.6)
                ax1.set_xlabel("days")
                ax1.set_ylabel("moisture (0..1)", color="tab:green")
                ax1.tick_params(axis="y", labelcolor="tab:green")

                ax2 = ax1.twinx()
                ax2.plot(t_days, temp_series, label="temperature", color="tab:orange", alpha=0.85)
                ax2.set_ylabel("temperature (C)", color="tab:orange")
                ax2.tick_params(axis="y", labelcolor="tab:orange")

                # 标记浇水次数
                water_idx = np.where(np.array(water_series) == 1)[0]
                ax1.scatter(t_days[water_idx], np.array(moisture_series)[water_idx], s=25, color="tab:blue", label="watering")

                plt.title("IoT Garden (Simulation)")
                fig.tight_layout()
                plt.savefig(args.output, dpi=160)

                # CSV
                with open(args.csv, "w", encoding="utf-8", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(["t_days", "soil_moisture", "temperature_c", "watered"])
                    for ti, m, temp, wd in zip(t_days, moisture_series, temp_series, water_series):
                        w.writerow([f"{ti:.4f}", f"{m:.4f}", f"{temp:.3f}", int(wd)])

                print(f"[OK] Saved: {args.output}, {args.csv}")


            if __name__ == "__main__":
                main()
            """
        )

    if n == 15:
        return textwrap.dedent(
            """\
            import argparse
            import math
            import numpy as np

            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt


            def synth_sine(freq: float, sample_rate: int, duration: float, noise: float = 0.02) -> np.ndarray:
                t = np.linspace(0.0, duration, int(sample_rate * duration), endpoint=False)
                sig = np.sin(2.0 * np.pi * freq * t)
                sig = sig + np.random.normal(0.0, noise, size=sig.shape)
                # 轻微幅度随机化
                sig = sig * (0.6 + 0.6 * np.random.rand())
                return sig.astype(np.float32)


            def features_fft(sig: np.ndarray, sample_rate: int, bins: int = 64) -> np.ndarray:
                # 取半边 FFT 幅度谱并做 log 压缩
                spec = np.fft.rfft(sig)
                mag = np.abs(spec)
                logmag = np.log1p(mag)
                # 对频谱做降维采样
                if len(logmag) <= bins:
                    return logmag
                idx = np.linspace(0, len(logmag) - 1, bins).astype(int)
                return logmag[idx].astype(np.float32)


            def nearest_centroid_predict(x: np.ndarray, centroids: dict[float, np.ndarray]) -> float:
                best_label = None
                best_dist = None
                for label, c in centroids.items():
                    d = float(np.sum((x - c) ** 2))
                    if best_dist is None or d < best_dist:
                        best_dist = d
                        best_label = label
                assert best_label is not None
                return float(best_label)


            def main() -> None:
                ap = argparse.ArgumentParser(description="Toy audio ML classifier (synthetic sine tones)")
                ap.add_argument("--seed", type=int, default=0)
                ap.add_argument("--sample-rate", type=int, default=22050)
                ap.add_argument("--duration", type=float, default=0.35)
                ap.add_argument("--noise", type=float, default=0.03)
                ap.add_argument("--train-per-class", type=int, default=30)
                ap.add_argument("--test-per-class", type=int, default=8)
                ap.add_argument("--freqs", type=str, default="220,330,440,550", help="Comma-separated frequencies")
                ap.add_argument("--output", type=str, default="audio_ml_result.png")
                args = ap.parse_args()

                np.random.seed(args.seed)
                freqs = [float(x.strip()) for x in args.freqs.split(",") if x.strip()]

                # 训练：每类取特征均值作为“最近均值分类器”
                centroids: dict[float, np.ndarray] = {}
                train_counts: dict[float, int] = {f: 0 for f in freqs}

                for f in freqs:
                    feats = []
                    for _ in range(max(1, args.train_per_class)):
                        sig = synth_sine(f, args.sample_rate, args.duration, noise=args.noise)
                        feats.append(features_fft(sig, args.sample_rate))
                    feats_arr = np.stack(feats, axis=0)
                    centroids[f] = feats_arr.mean(axis=0)
                    train_counts[f] = feats_arr.shape[0]

                # 测试
                correct = 0
                total = 0
                y_true = []
                y_pred = []
                for f in freqs:
                    for _ in range(max(1, args.test_per_class)):
                        sig = synth_sine(f, args.sample_rate, args.duration, noise=args.noise)
                        x = features_fft(sig, args.sample_rate)
                        pred = nearest_centroid_predict(x, centroids)
                        y_true.append(f)
                        y_pred.append(pred)
                        if abs(pred - f) < 1e-6:
                            correct += 1
                        total += 1

                acc = correct / max(1, total)
                print(f"[OK] Accuracy: {acc:.3f} (correct={correct}, total={total})")

                # 可视化：展示每类特征中心的散点（取前两个维度）
                plt.figure(figsize=(7, 5))
                for f in freqs:
                    c = centroids[f]
                    plt.scatter([c[0]], [c[1]], s=80, label=f"{f}Hz")
                plt.title(f"Nearest-centroid (toy ML) centers, acc={acc:.3f}")
                plt.xlabel("feature[0]")
                plt.ylabel("feature[1]")
                plt.legend()
                plt.tight_layout()
                plt.savefig(args.output, dpi=160)
                print(f"[OK] Saved: {args.output}")


            if __name__ == "__main__":
                main()
            """
        )

    raise ValueError(f"Unsupported chapter_number: {n}")


def normalize_generated_code(code: str) -> str:
    """
    有些章节模板在字符串写法上会引入“整段多余缩进”（例如所有行都多了 12 个空格）。
    这会导致 Python 抛出 IndentationError。这里做一次轻量的缩进规范化：
    - 先去掉首尾空白行
    - 若最小缩进为 0，则只在“次小缩进”明显偏大（>=8）时统一左移该偏大缩进
    """
    code = code.replace("\t", "    ")
    lines = code.splitlines()

    while lines and lines[0].strip() == "":
        lines.pop(0)
    while lines and lines[-1].strip() == "":
        lines.pop()

    if not lines:
        return ""

    indents = [len(line) - len(line.lstrip(" ")) for line in lines if line.strip()]
    if not indents:
        return "\n".join(lines) + "\n"

    min_indent = min(indents)
    if min_indent == 0:
        positive = [i for i in indents if i > 0]
        if positive:
            candidate = min(positive)
            # 只有在“异常大缩进”时才修正，避免误伤正常 4 空格缩进
            if candidate >= 8:
                min_indent = candidate

    normalized: list[str] = []
    for line in lines:
        if line.strip() == "":
            normalized.append("")
            continue
        if min_indent <= 0:
            # 正常模板：保留原始缩进
            normalized.append(line)
            continue

        prefix = " " * min_indent
        if line.startswith(prefix):
            normalized.append(line[min_indent:])
        else:
            # 兜底：如果某行缩进不足以被统一左移，保留原缩进，避免破坏代码结构
            normalized.append(line)

    return "\n".join(normalized).rstrip() + "\n"


def write_text(path: Path, content: str, *, force: bool) -> None:
    if path.exists() and not force:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def generate_projects(force: bool) -> None:
    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)

    for ch in CHAPTERS:
        slug = ch["project_slug"]
        chapter_dir = PROJECTS_DIR / slug

        app_py = chapter_dir / "app.py"
        readme = chapter_dir / "README.md"
        req = chapter_dir / "requirements.txt"

        app_code = normalize_generated_code(render_app_py(ch))
        readme_code = render_readme(ch)
        req_code = "\n".join(ch["dependencies"]) + ("\n" if ch["dependencies"] else "")

        write_text(app_py, app_code, force=force)
        write_text(readme, readme_code, force=force)
        write_text(req, req_code, force=force)

    print(f"[OK] Generated {len(CHAPTERS)} chapter projects under: {PROJECTS_DIR}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate book chapter projects (app.py + README + requirements)")
    ap.add_argument("--force", action="store_true", help="Overwrite existing generated files")
    args = ap.parse_args()
    generate_projects(force=args.force)


if __name__ == "__main__":
    main()

