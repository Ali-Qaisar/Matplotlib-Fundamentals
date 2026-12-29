"""Subplots & Layouts — see THEORY.md for explanations."""
from pathlib import Path
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
visits = [60, 72, 68, 95, 110]
orders = [12, 15, 14, 21, 25]
mobile = [35, 45, 40, 55, 65]
desktop = [25, 27, 28, 40, 45]

fig, axes = plt.subplots(2, 2, figsize=(10, 6), sharex=True)
axes[0, 0].plot(days, visits, marker="o", color="#2563eb")
axes[0, 0].set(title="Total visits", ylabel="Visitors")
axes[0, 1].bar(days, orders, color="#14b8a6")
axes[0, 1].set(title="Orders placed", ylabel="Orders")
axes[1, 0].plot(days, mobile, marker="s", color="#7c3aed")
axes[1, 0].set(title="Mobile visits", xlabel="Day", ylabel="Visitors")
axes[1, 1].plot(days, desktop, marker="^", color="#d97706")
axes[1, 1].set(title="Desktop visits", xlabel="Day", ylabel="Visitors")

fig.suptitle("Weekly store dashboard", fontsize=16)
fig.tight_layout()

output = Path(__file__).with_name("output")
output.mkdir(exist_ok=True)
fig.savefig(output / "04_subplots.png", dpi=160)
plt.show()
