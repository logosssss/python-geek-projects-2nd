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
