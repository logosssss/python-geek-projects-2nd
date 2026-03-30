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
