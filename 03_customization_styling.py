"""Customization & Styling — see THEORY.md for explanations."""
from pathlib import Path
import matplotlib.pyplot as plt

weeks = [1, 2, 3, 4, 5, 6]
actual = [72, 81, 79, 94, 101, 117]
target = [80, 85, 90, 95, 100, 105]

plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(weeks, actual, label="Actual", color="#2563eb",
        marker="o", linestyle="-", linewidth=2.5)
ax.plot(weeks, target, label="Target", color="#d97706",
        marker="s", linestyle="--", linewidth=2)
ax.set_title("Weekly orders | Actual vs target", fontsize=16, fontweight="bold")
ax.set_xlabel("Week")
ax.set_ylabel("Orders")
ax.set_xlim(0.7, 6.3)
ax.set_ylim(0, 130)
ax.legend(loc="upper left")
ax.grid(axis="y", alpha=0.35)
ax.annotate("Target exceeded", xy=(6, 117), xytext=(4, 120),
            arrowprops={"arrowstyle": "->", "color": "#475569"})

output = Path(__file__).with_name("output")
output.mkdir(exist_ok=True)
fig.tight_layout()
fig.savefig(output / "03_styling.png", dpi=160)
plt.show()
