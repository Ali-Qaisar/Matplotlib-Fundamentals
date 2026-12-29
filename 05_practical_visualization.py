"""Practical Data Visualization (NumPy + Pandas) — see THEORY.md for explanations."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "day": pd.date_range("2026-12-01", periods=10),
    "revenue": [90, 105, 98, 120, 135, 130, 150, 155, 165, 320]
})
df = df.dropna().sort_values("day")
values = df["revenue"].to_numpy()
q1, q3 = np.percentile(values, [25, 75])
iqr = q3 - q1
outliers = df[(df["revenue"] < q1 - 1.5 * iqr) |
              (df["revenue"] > q3 + 1.5 * iqr)]

fig, axes = plt.subplots(1, 3, figsize=(13, 4.5))
df.plot(x="day", y="revenue", ax=axes[0], marker="o",
        color="#2563eb", legend=False, rot=30, x_compat=True)
axes[0].scatter(mdates.date2num(outliers["day"].to_numpy()), outliers["revenue"],
                color="#e11d48", label="Potential outlier", zorder=3)
axes[0].set(title="Revenue trend", xlabel="Date", ylabel="Revenue ($)")
axes[0].legend(fontsize=8)
axes[1].hist(values, bins=6, color="#14b8a6", edgecolor="white")
axes[1].set(title="Revenue distribution", xlabel="Revenue ($)", ylabel="Frequency")
axes[2].boxplot(values)
axes[2].set(title="Revenue spread", ylabel="Revenue ($)")
axes[2].set_xticks([])
fig.suptitle("CartLens | Data exploration", fontsize=16)
fig.tight_layout()

print(f"Mean revenue: ${values.mean():.2f}")
print("Potential outliers:")
print(outliers.to_string(index=False))

output = Path(__file__).with_name("output")
output.mkdir(exist_ok=True)
fig.savefig(output / "05_practical.png", dpi=160)
plt.show()
