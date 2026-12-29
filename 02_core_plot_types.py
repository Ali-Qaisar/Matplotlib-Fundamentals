"""Core Plot Types — see THEORY.md for explanations."""
from pathlib import Path
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
sales = [120, 155, 142, 190, 210]
products = ["Books", "Gaming", "Tech"]
units = [18, 27, 35]
orders = [12, 15, 15, 18, 20, 22, 24, 28, 30, 65]

fig, axes = plt.subplots(2, 4, figsize=(13, 7))
a, b, c, d, e, f, g, h = axes.ravel()

a.plot(days, sales, marker="o")
a.set(title="Line: sales trend", xlabel="Day", ylabel="Sales ($)")
b.bar(products, units, color="#14b8a6")
b.set(title="Bar: units", ylabel="Units")
c.barh(products, units, color="#f59e0b")
c.set(title="Horizontal bar", xlabel="Units")
d.scatter([10, 15, 20, 25, 30], sales, color="#7c3aed")
d.set(title="Scatter: visits vs sales", xlabel="Visits", ylabel="Sales ($)")
e.hist(orders, bins=6, color="#2563eb", edgecolor="white")
e.set(title="Histogram: order values", xlabel="Order ($)", ylabel="Frequency")
f.boxplot(orders)
f.set(title="Box plot: outliers", ylabel="Order ($)")
f.set_xticks([])
g.pie(units, labels=products, autopct="%1.0f%%", startangle=90)
g.set_title("Pie: unit share")
h.axis("off")
fig.suptitle("Seven essential chart types", fontsize=16)

output = Path(__file__).with_name("output")
output.mkdir(exist_ok=True)
fig.tight_layout()
fig.savefig(output / "02_core_plots.png", dpi=160)
plt.show()
