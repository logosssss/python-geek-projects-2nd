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
        f.write("i,sample\n")
        for i, s in enumerate(samples):
            f.write(f"{i},{s}\n")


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
