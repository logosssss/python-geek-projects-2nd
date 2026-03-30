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
