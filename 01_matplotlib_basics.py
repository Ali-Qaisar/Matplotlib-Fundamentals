"""Matplotlib Basics — see THEORY.md for explanations."""
from pathlib import Path
import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [120, 155, 142, 190, 210]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(days, sales, marker="o", color="#2563eb")
ax.set(title="Daily shop sales", xlabel="Day", ylabel="Sales ($)")
ax.grid(alpha=0.25)

output = Path(__file__).with_name("output")
output.mkdir(exist_ok=True)
plt.tight_layout()
plt.savefig(output / "01_basics.png", dpi=160)
plt.show()
