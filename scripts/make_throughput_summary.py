import matplotlib.pyplot as plt
from pathlib import Path

configs = [
    "DDR4\n1ch 128b\nRow",
    "DDR4\n1ch 128b\nTile",
    "DDR4\n4ch 128b\nRow",
    "HBM3\n1ch 2pc\n32b Row",
    "HBM3\n8ch 2pc\n32b Row",
    "HBM3\n16ch 2pc\n32b Row",
]

throughput = [10.90, 15.18, 31.81, 31.98, 31.99, 31.99]

output_dir = Path("images")
output_dir.mkdir(exist_ok=True)

plt.figure(figsize=(11, 6))
bars = plt.bar(configs, throughput)

plt.title("Throughput Comparison Across DDR4 and HBM3 Configurations")
plt.ylabel("Throughput (B/cycle)")
plt.xlabel("Memory Configuration")
plt.ylim(0, 36)
plt.grid(axis="y", linestyle="--", alpha=0.4)

for bar, value in zip(bars, throughput):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{value:.2f}",
        ha="center",
        va="bottom",
        fontsize=9,
    )

plt.tight_layout()
plt.savefig(output_dir / "throughput_summary.png", dpi=300)
plt.close()

print("Saved images/throughput_summary.png")