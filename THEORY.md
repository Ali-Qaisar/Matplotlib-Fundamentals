# Matplotlib Fundamentals — Theory & Meeting Notes

## Why Matplotlib?

Matplotlib is a Python library that helps us turn raw data into charts. Instead of reading thousands of values, we can see changes over time, compare categories, understand how data is distributed, and spot unusual observations. In AI/ML it is commonly used for exploratory data analysis (EDA), looking at features, visualizing predictions, comparing model performance, and monitoring training/validation loss.

## 1. Matplotlib Basics

**Import:** `import matplotlib.pyplot as plt` gives access to pyplot, a collection of functions for creating, customizing, displaying and saving plots. `plt` is simply an alias.

| Concept / function | What it means |
| --- | --- |
| Figure | The entire canvas or window containing the charts. |
| Axes | A single plotting area within a Figure. A Figure can contain several Axes. |
| Axis | The x-axis or y-axis scale, including tick positions and labels. |
| `plt.figure()` | Creates an empty figure; axes can be added afterwards. |
| `fig, ax = plt.subplots()` | Creates a Figure and one Axes together. |
| `ax.plot(x, y)` | Draws a line using paired x and y values on a specific Axes. |
| `plt.show()` | Displays the figures using the active plotting backend. |
| `plt.savefig("plot.png", dpi=160)` | Saves the current figure to a file at the chosen resolution. |
| `fig.savefig(...)` | Saves the specified Figure instead of whichever one is current. |

**Two interfaces:** pyplot's stateful interface (e.g. `plt.plot()`) works with the current figure/axes. The object-oriented interface uses explicit objects (e.g. `ax.plot()`); it is more convenient when controlling several subplots. A backend renders the figure on screen or into a file; PNG is raster, while SVG and PDF support vector graphics. Save before calling `show()` because a blocking display may close the figure. DPI controls the resolution of raster output.

**Script 01:** draws five days of fictional sales, adds titles and labels, saves the result, and displays it.

## 2. Core Plot Types

Choose a chart based on the question you want your data to answer.

| Plot | Function | Best use | How to read it |
| --- | --- | --- | --- |
| Line | `plot(x, y)` | Trends over ordered values, especially time | A rising or falling line shows change. |
| Bar | `bar(categories, heights)` | Comparing distinct categories | Taller bars represent larger values. Start the numerical axis at zero. |
| Horizontal bar | `barh(categories, widths)` | Category comparisons with long labels | Longer bars indicate larger values. |
| Scatter | `scatter(x, y)` | Relationships between two numerical variables | Each dot is a pair of measurements; look for patterns, clusters and outliers. Correlation is not causation. |
| Histogram | `hist(values, bins=6)` | Seeing the distribution of one numerical feature | The bars show how many values fall in each numeric interval by default. |
| Box plot | `boxplot(values)` | Comparing spread and detecting potential outliers | The box spans Q1 to Q3; the line inside is the median. |
| Pie | `pie(values, labels=..., autopct="%1.0f%%")` | Showing parts of a meaningful whole | Each slice shows a category's share of the total. Use nonnegative values with a positive sum. |

**Histogram vs bar chart:** A histogram groups numerical values into continuous intervals (bins), while a bar chart compares separate categories. Changing the number or width of bins affects how the distribution appears.

**Box plot details:**
- Q1: 25th percentile; median: 50th percentile; Q3: 75th percentile.
- IQR (interquartile range) = Q3 − Q1; it measures the spread of the middle 50% of values.
- In Matplotlib's default box plot, whiskers extend to the most extreme observations within 1.5 × IQR of the respective quartile.
- Observations below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR are shown as potential outliers. A flagged value is not automatically incorrect.

**Scatter:** If points slope upward, the variables tend to increase together; if downward, they tend to move in opposite directions. A plot alone cannot prove that one variable causes the other.

**Script 02:** demonstrates all seven chart types using small store datasets. Uses a grid of plots and hides the unused eighth panel.

## 3. Customization & Styling

Good styling makes a chart accurate and easy to read rather than merely attractive.

| Function or argument | Purpose |
| --- | --- |
| `figsize=(9, 5)` | Sets the figure size in inches (width, height). |
| `ax.set_title()` | Names the chart. |
| `ax.set_xlabel()`, `ax.set_ylabel()` | Describe the variables and units along the axes. |
| `label="Actual"`, `ax.legend()` | Names a series and displays a key identifying each series. |
| `color="#2563eb"` | Changes the color; named colors and hex codes are supported. |
| `marker="o"` or `"s"` | Adds circle or square symbols at data points. |
| `linestyle="-"` or `"--"` | Changes the pattern to solid or dashed. |
| `linewidth=2.5` | Controls line thickness. |
| `ax.grid(axis="y", alpha=0.35)` | Helps estimate values using faint horizontal grid lines. |
| `alpha` | Controls opacity, from 0 (transparent) to 1 (opaque). |
| `ax.set_xlim(min, max)`, `ax.set_ylim(min, max)` | Limit the visible x and y ranges without changing underlying data. The pyplot forms are `plt.xlim()` and `plt.ylim()`. |
| `plt.style.use()` | Applies a predefined set of appearance settings. |
| `ax.annotate()` | Adds a text note, optionally with an arrow pointing to a specific value. |

Use meaningful axis labels and units, consistent colors, and readable labels. Use different markers and line patterns when comparing series so the chart does not depend on color alone. Avoid misleading axis limits or unnecessary decoration.

**Script 03:** compares actual vs target weekly orders with distinct colors, markers, line styles, a legend, grid and an annotation noting when the target was exceeded.

## 4. Subplots & Layouts

Subplots allow several charts to be placed on one Figure. They are useful for dashboards, comparing multiple variables or studying multiple aspects of one dataset.

- `fig, axes = plt.subplots(2, 2, figsize=(10, 6))` creates two rows and two columns, giving four Axes.
- `axes[0, 0]` selects the first row and first column. With a 1×N grid, the default result is normally a one-dimensional array; `axes.ravel()` flattens a grid into one dimension.
- `sharex=True` makes panels use a common horizontal scale. `sharey=True` uses a common vertical scale. Only share a scale when the variables/units are comparable.
- `fig.suptitle()` names the whole figure; `ax.set_title()` names one subplot.
- `fig.tight_layout()` adjusts spacing to reduce overlapping labels and titles. Alternatively, `layout="constrained"` enables automatic layout management when creating the figure.

**Script 04:** displays total visits, orders, mobile visits and desktop visits in a 2×2 dashboard. Uses a shared day axis and separate y-axes because visits and orders are different measures.

## 5. Practical Data Visualization

NumPy, Pandas and Matplotlib complement one another:

- **NumPy** works with numerical arrays and performs fast calculations.
- **Pandas** works with labeled Series and DataFrames, including cleaning, filtering and sorting data.
- **Matplotlib** plots the arrays or DataFrame values to help us interpret them.

| Function | Purpose in the practical script |
| --- | --- |
| `pd.DataFrame()` | Builds a labeled table containing dates and revenue. |
| `pd.date_range()` | Creates a sequence of daily dates. |
| `dropna()` | Removes rows with missing values. In real projects, consider whether imputing is better. |
| `sort_values("day")` | Orders the observations by date before plotting the trend. |
| `to_numpy()` | Converts the revenue Series to a NumPy array. |
| `np.percentile(values, [25,75])` | Computes Q1 and Q3. |
| `df[condition]` | Boolean filtering selects rows matching the outlier conditions. |
| `df.plot(x="day", y="revenue", ax=axes[0])` | Plots the DataFrame directly into a selected Matplotlib subplot. |
| `x_compat=True` | Uses standard Matplotlib date coordinates for consistent overlays. |
| `mdates.date2num()` | Converts dates to Matplotlib numeric coordinates so scatter markers align with the date line plot. |
| `ax.scatter()` | Highlights flagged observations on the line chart. |
| `hist()`, `boxplot()` | Show revenue frequency and spread using the NumPy array. |
| `values.mean()` | Calculates the arithmetic mean of the observations. |
| `Path(__file__).with_name("output")` | Locates the output folder beside the script so plots can be saved reliably. |

**Three questions for exploratory analysis:**
1. Trend: Are values rising, falling, or changing over time?
2. Distribution: Which values are most common? Is the distribution skewed?
3. Outliers: Are some values unusually large or small? Could they indicate errors or legitimate exceptions?

**Script 05:** plots fictional CartLens revenue, shows its histogram and box plot, then prints mean revenue and potential outliers. For these ten observations, Q1 = 108.75, Q3 = 153.75, IQR = 45, and the upper fence = 221.25. Revenue of $320 is a potential outlier; it may actually be a valid large sale, so investigate before deleting it.

## Quick meeting questions

- **Why Matplotlib?** To understand data visually and communicate trends, patterns, distributions and model performance.
- **Figure vs Axes?** A Figure is the whole canvas, Axes is one chart area, Axis is an individual coordinate scale.
- **Why use OOP?** It gives explicit control of each chart independently, particularly when a figure has multiple subplots.
- **How do we save charts?** With `plt.savefig()` or `fig.savefig()`, before displaying them.
- **How do we detect an outlier?** Use visualization such as a box plot and a rule such as the 1.5-IQR thresholds; investigate flagged values.

## Official references

- [Matplotlib quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib plot types](https://matplotlib.org/stable/plot_types/index.html)
- [Pandas visualization guide](https://pandas.pydata.org/docs/user_guide/visualization.html)
