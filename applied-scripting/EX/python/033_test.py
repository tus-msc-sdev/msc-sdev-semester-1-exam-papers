import os
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def report(number, name, answer, proof, expected, actual, passed):
    print(f"\nQuestion {number}: {name}")
    print(f"Correct answer: {answer}")
    print("Proof code:")
    for line in proof.strip().splitlines():
        print("    " + line)
    print(f"Expected: {expected}")
    print(f"Outcome:  {actual}")
    print("TEST: " + ("PASS" if passed else "FAIL"))


def test_q13():
    fig, ax = plt.subplots()
    ax.pie([1, 2, 3], autopct="%.1f%%")
    actual = [t.get_text() for t in ax.texts]
    expected = ["16.7%", "33.3%", "50.0%"]
    passed = actual == expected
    report(13, "Pie-chart percentage formatting",
           '(d) autopct="%.1f%%"',
           'ax.pie([1, 2, 3], autopct="%.1f%%")',
           expected, actual, passed)
    plt.close(fig)
    return passed


def test_q14():
    fig, ax = plt.subplots()
    data = {"Apples": 4, "Bananas": 7, "Oranges": 2}
    ax.barh(data.keys(), data.values())
    actual = ([t.get_text() for t in ax.get_yticklabels()],
              [p.get_width() for p in ax.patches])
    expected = (list(data.keys()), list(data.values()))
    passed = actual == expected
    report(14, "Horizontal bar chart",
           "(c) ax.barh(data.keys(), data.values())",
           "ax.barh(data.keys(), data.values())",
           expected, actual, passed)
    plt.close(fig)
    return passed


def test_q15():
    fig, ax = plt.subplots()
    data = {"Apples": 4, "Bananas": 7, "Oranges": 2}
    ax.barh(data.keys(), data.values())
    for index, value in enumerate(data.values()):
        ax.text(value, index, str(value))
    actual = [(t.get_position(), t.get_text()) for t in ax.texts]
    expected = [((4, 0), "4"), ((7, 1), "7"), ((2, 2), "2")]
    passed = actual == expected
    report(15, "Values at ends of horizontal bars",
           "(a) ax.text(value, index, str(value))",
           "for index, value in enumerate(data.values()):\n"
           "    ax.text(value, index, str(value))",
           expected, actual, passed)
    plt.close(fig)
    return passed


def test_q16():
    fig, ax = plt.subplots()
    data = {"Apples": 4, "Bananas": 7, "Oranges": 2}
    ax.bar(data.keys(), data.values())
    for index, value in enumerate(data.values()):
        ax.text(index, value, str(value))
    actual = [(t.get_position(), t.get_text()) for t in ax.texts]
    expected = [((0, 4), "4"), ((1, 7), "7"), ((2, 2), "2")]
    passed = actual == expected
    report(16, "Values at ends of vertical bars",
           "(b) ax.text(index, value, str(value))",
           "for index, value in enumerate(data.values()):\n"
           "    ax.text(index, value, str(value))",
           expected, actual, passed)
    plt.close(fig)
    return passed


def test_q17():
    sample = [1, 2, 3, 4, 5, 6, 7, 8]
    q1, median, q3 = np.percentile(sample, [25, 50, 75])
    expected = "50% of observations (from Q1 to Q3)"
    actual = f"{75 - 25}% of observations (Q1={q1}, median={median}, Q3={q3})"
    passed = (q1, median, q3) == (2.75, 4.5, 6.25)
    report(17, "Percentage of data inside the box",
           "(e) 50%",
           "q1, median, q3 = np.percentile(sample, [25, 50, 75])\n"
           "# The box extends from the 25th to the 75th percentile.",
           expected, actual, passed)
    return passed


def test_q18():
    fig, ax = plt.subplots()
    data_dict = {
        "Group A": [1, 2, 3, 4],
        "Group B": [2, 4, 6, 8],
        "Group C": [3, 5, 7, 9],
    }
    result = ax.boxplot(data_dict.values())
    actual = len(result["boxes"])
    expected = len(data_dict)
    passed = actual == expected
    report(18, "Box plot from dictionary values",
           "(c) ax.boxplot(data_dict.values())",
           "ax.boxplot(data_dict.values())",
           f"{expected} box plots", f"{actual} box plots", passed)
    plt.close(fig)
    return passed


def test_q19():
    fig, ax = plt.subplots()
    fig.suptitle("Some Visualisations")
    actual = fig._suptitle.get_text() if fig._suptitle else None
    expected = "Some Visualisations"
    passed = actual == expected
    report(19, "Overall figure title",
           '(b) fig.suptitle("Some Visualisations")',
           'fig.suptitle("Some Visualisations")',
           expected, actual, passed)
    plt.close(fig)
    return passed


def test_q20():
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [2, 4, 3])
    with tempfile.TemporaryDirectory() as folder:
        filename = os.path.join(folder, "quiz_visualisation.png")
        fig.savefig(filename)
        actual = os.path.isfile(filename) and os.path.getsize(filename) > 0
        expected = True
        passed = actual is expected
        report(20, "Save a figure to a file",
               "(e) fig.savefig(filename)",
               "fig.savefig(filename)",
               expected, actual, passed)
    plt.close(fig)
    return passed


def main():
    tests = [test_q13, test_q14, test_q15, test_q16,
             test_q17, test_q18, test_q19, test_q20]
    results = [test() for test in tests]
    print(f"\nSUMMARY: {sum(results)}/{len(results)} tests passed.")
    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
