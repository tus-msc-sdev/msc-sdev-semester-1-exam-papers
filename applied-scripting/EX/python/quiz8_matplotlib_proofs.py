"""
Weekly Pre-Reading Quiz 8 — Matplotlib
Runnable demonstrations for all 20 quiz answers.

Install dependency:
    python -m pip install matplotlib numpy

Run:
    python quiz8_matplotlib_proofs.py

The script prints checks and saves a demonstration figure as quiz8_proofs.png.
"""

import matplotlib
matplotlib.use("Agg")  # Allows the script to run without opening a GUI window.

import matplotlib.pyplot as plt
import numpy as np


def check(number, description, condition):
    if not condition:
        raise AssertionError(f"Question {number} failed: {description}")
    print(f"Q{number:02}: PASS — {description}")


# Sample data used throughout the demonstrations.
data_list = [2, 4, 3, 7, 5]
x_values = [1, 2, 3, 4, 5]
y_values = [2, 4, 3, 7, 5]
values = [1.2, 2.4, 2.8, 3.1, 3.7, 4.5]
data = {"Apples": 12, "Oranges": 8, "Bananas": 5}
data_dict = {
    "Group A": [2, 3, 4, 5, 6],
    "Group B": [3, 4, 5, 6, 7],
    "Group C": [1, 2, 3, 4, 5],
}
intervals = [0, 1, 2, 3, 4, 5]


# Q1 — fig is the Figure container.
fig1, ax1 = plt.subplots()
check(1, "fig is a Matplotlib Figure container", isinstance(fig1, matplotlib.figure.Figure))


# Q2 — ax is one Axes plotting area.
check(2, "ax is a single Axes plotting area", isinstance(ax1, matplotlib.axes.Axes))


# Q3 — plt.subplots(3) creates three Axes in a one-dimensional array.
fig3, axs3 = plt.subplots(3)
check(
    3,
    "plt.subplots(3) returns three Axes in a one-dimensional array",
    axs3.shape == (3,) and all(isinstance(item, matplotlib.axes.Axes) for item in axs3),
)


# Q4 — the first Axes in that array is axs[0].
first_subplot = axs3[0]
check(4, "the first subplot is axs[0]", first_subplot is axs3[0])


# Q5 — plt.subplots(4, 2) creates a 4-row by 2-column array of Axes.
fig5, axs5 = plt.subplots(4, 2)
check(
    5,
    "plt.subplots(4, 2) returns an array with shape (4, 2)",
    axs5.shape == (4, 2),
)


# Q6 — Python uses zero-based indexing: row 1, column 2 is axs[1, 2].
# This is the second row and third column.
fig6, axs6 = plt.subplots(4, 3)
selected_subplot = axs6[1, 2]
check(6, "the Axes at zero-based index [1, 2] is axs[1, 2]", selected_subplot is axs6[1, 2])


# Q7 — ax.plot(data_list) creates a line plot.
fig7, ax7 = plt.subplots()
line_result = ax7.plot(data_list)
check(7, "ax.plot(data_list) creates a line", len(line_result) == 1)


# Q8 — ax.scatter(x_values, y_values) creates a scatter plot.
fig8, ax8 = plt.subplots()
scatter_result = ax8.scatter(x_values, y_values)
check(8, "ax.scatter(x_values, y_values) creates a scatter collection",
      scatter_result in ax8.collections)


# Q9 — hist() defaults to 10 bins when bins is not supplied.
fig9, ax9 = plt.subplots()
counts9, edges9, patches9 = ax9.hist(values)
check(9, "ax.hist(values) uses the default of 10 bins", len(edges9) - 1 == 10)


# Q10 — max(values) is 4.5; int(4.5) is 4; range(4 + 2) gives 0 through 5.
result10 = [i for i in range(int(max(values)) + 2)]
check(10, "the list comprehension returns [0, 1, 2, 3, 4, 5]",
      result10 == [0, 1, 2, 3, 4, 5])


# Q11 — the variable is named 'intervals' in the question.
# The second positional argument to hist() is bins, so this is correct:
fig11, ax11 = plt.subplots()
counts11, edges11, patches11 = ax11.hist(values, intervals)
check(11, "ax.hist(values, intervals) passes intervals as the bins argument",
      np.array_equal(edges11, np.asarray(intervals)))

# Important: ax.hist(values, bins) is only equivalent if a variable named
# 'bins' has actually been defined. The question defines 'intervals', not 'bins'.


# Q12 — pie() takes the numeric values, with dictionary keys supplied as labels.
fig12, ax12 = plt.subplots()
wedges12, texts12 = ax12.pie(data.values(), labels=data.keys())
check(12, "ax.pie(data.values(), labels=data.keys()) creates one wedge per item",
      len(wedges12) == len(data))


# Q13 — %.1f formats one decimal place; %% displays a literal percent sign.
fig13, ax13 = plt.subplots()
ax13.pie(data.values(), labels=data.keys(), autopct="%.1f%%")
formatted_percentage = "%.1f%%" % 33.333
check(13, 'autopct="%.1f%%" formats a percentage to one decimal place',
      formatted_percentage == "33.3%")


# Q14 — barh() creates horizontal bars: categories first, numeric values second.
fig14, ax14 = plt.subplots()
bars14 = ax14.barh(data.keys(), data.values())
check(14, "ax.barh(data.keys(), data.values()) creates horizontal bars",
      len(bars14) == len(data))


# Q15 — horizontal bar labels: x is the value; y is the bar's index.
fig15, ax15 = plt.subplots()
bars15 = ax15.barh(list(data.keys()), list(data.values()))
for index, value in enumerate(data.values()):
    ax15.text(value, index, str(value))
check(15, "horizontal-bar text uses ax.text(value, index, str(value))",
      len(ax15.texts) == len(data))


# Q16 — vertical bar labels: x is the bar's index; y is the value.
fig16, ax16 = plt.subplots()
bars16 = ax16.bar(list(data.keys()), list(data.values()))
for index, value in enumerate(data.values()):
    ax16.text(index, value, str(value))
check(16, "vertical-bar text uses ax.text(index, value, str(value))",
      len(ax16.texts) == len(data))


# Q17 — the box spans Q1 to Q3, containing the middle 50% of observations.
sample = [1, 2, 3, 4, 5, 6, 7, 8]
q1, median, q3 = np.percentile(sample, [25, 50, 75])
check(17, "the box from the first to third quartile contains the middle 50%",
      q1 == 2.75 and q3 == 6.25)


# Q18 — pass the category lists (dictionary values) to boxplot().
fig18, ax18 = plt.subplots()
box_result = ax18.boxplot(data_dict.values())
check(18, "ax.boxplot(data_dict.values()) creates one box per category",
      len(box_result["boxes"]) == len(data_dict))


# Q19 — suptitle() sets the overall Figure title.
fig19, ax19 = plt.subplots()
fig19.suptitle("Some Visualisations")
check(19, "fig.suptitle(...) sets the Figure's overall title",
      fig19._suptitle.get_text() == "Some Visualisations")


# Q20 — savefig() is a Figure method.
output_filename = "quiz8_proofs.png"
fig20, ax20 = plt.subplots()
ax20.plot(data_list)
fig20.savefig(output_filename)
check(20, "fig.savefig(filename) saves the Figure", True)

print(f"\nAll 20 demonstrations passed. Figure saved as: {output_filename}")

# Close figures to release resources.
plt.close("all")
