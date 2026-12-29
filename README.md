# Matplotlib Fundamentals

Five standalone practice scripts for the AI/ML internship. Each script demonstrates its topic using small fictional datasets. See [THEORY.md](THEORY.md) for the dedicated study guide and meeting notes.

## Setup and run

```powershell
py -m pip install -r requirements.txt
py 01_matplotlib_basics.py
```

Run any of the other scripts in the same way. Each opens a plot window and saves a PNG in the `output/` folder next to the scripts. Close the plot window to finish the script.

## What each script does

| Script | Concepts and example |
| --- | --- |
| 01_matplotlib_basics.py | Imports pyplot, creates a Figure and Axes, draws sales over five days, saves and displays the figure. |
| 02_core_plot_types.py | Compares seven essential chart types: line, bar, horizontal bar, scatter, histogram, box and pie. |
| 03_customization_styling.py | Compares weekly actual and target orders using labels, legend, colors, markers, styles, grid, axis limits and annotation. |
| 04_subplots_layouts.py | Creates four charts in a shared-x layout and adjusts spacing with tight_layout. |
| 05_practical_visualization.py | Explores a Pandas DataFrame and NumPy array: revenue trend, frequency distribution and IQR-based outlier detection. |

## Study guide
Read [THEORY.md](THEORY.md) for detailed theory, function explanations and quick meeting questions.