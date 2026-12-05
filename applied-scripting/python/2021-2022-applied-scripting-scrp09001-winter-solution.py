"""Worked answers: SCRP09001-29426 Applied Scripting, Winter 2021/2022 (practical exam).

Tested against the module's own data files (top500_2021.csv, property_prices.txt).
Unit tests:            python -m pytest 2021-22-winter.py
Programs (Q3, Q4):     python 2021-22-winter.py <folder with the data files>
Interactive parts:     python 2021-22-winter.py --platonic | --birthdays | --lottery
Documentation (1b):    python -m pydoc -w <module name>   (writes <module name>.html)
"""
import re
import sys
from math import cos, pi, sqrt, tan
from pathlib import Path
from random import randint, sample

from pytest import approx


# ---------------------------------------------------------------- Question 1

def calc_surface_area(f, n, s):
    """
    Calculate the Surface Area of a Platonic Solid

    f - the number of faces
    n - the number of sides on each face
    s - the side length

    Returns the surface area
    """
    return f * n * s ** 2 / (4 * tan(pi / n))


def calc_volume(A, n, s, t):
    """
    Calculate the Volume of a Platonic Solid

    A - the surface area
    n - the number of sides
    s - the side length
    t - the angle in radians at each vertex (the dihedral angle between two faces)

    Returns the volume
    """
    return (A * s) / (6 * tan(pi / n)) * sqrt((1 - cos(t)) / (1 + cos(t)))


def question1a():
    while True:
        faces = int(input("Enter the number of faces: "))
        sides = int(input("Enter the number of sides: "))
        side_length = float(input("Enter the side length: "))
        angle = float(input("Enter the angle in radians between each vertex: "))
        surface_area = calc_surface_area(faces, sides, side_length)
        print(f"Surface Area: {surface_area:.1f}")
        print(f"Volume: {calc_volume(surface_area, sides, side_length, angle):.1f}")
        if input("\nDo another calculation (y/n)? ").lower() != "y":
            break


# Part (c): in a separate file these start with
#   from pytest import approx
#   from q1_platonic_solids import calc_surface_area
def test_calc_surface_area():
    assert calc_surface_area(6, 4, 5) == approx(150.00, abs=0.005)
    assert calc_surface_area(4, 3, 10) == approx(173.21, abs=0.005)


def test_calc_volume_matches_sample_output():
    # Figure 1-2's inputs, and the true volumes with the real dihedral angles
    assert calc_volume(150, 4, 5, 0.785) == approx(51.7, abs=0.05)
    assert calc_volume(173.205, 3, 10, 0.524) == approx(44.7, abs=0.05)
    assert calc_volume(150, 4, 5, pi / 2) == approx(125)                    # cube: 5 cubed
    assert calc_volume(173.205, 3, 10, 1.230959) == approx(117.85, abs=0.01)  # tetrahedron


# ---------------------------------------------------------------- Question 2

def birthday_simulation(num_simulations, num_people):
    num_duplicates = 0
    for _ in range(num_simulations):
        birthdays = [randint(1, 366) for _ in range(num_people)]
        if len(set(birthdays)) < num_people:
            num_duplicates += 1
    return num_duplicates / num_simulations


def question2a():
    num_simulations = int(input("How many simulations? "))
    num_people = int(input("\nHow many people? "))
    print(f"Percentage of simulations with a duplicate birthday: "
          f"{birthday_simulation(num_simulations, num_people):.1%}")


def test_birthday_paradox_is_about_half_at_23():
    assert birthday_simulation(20000, 23) == approx(0.506, abs=0.02)


def count_matches(numbers, users_numbers):
    return len(set(numbers) & set(users_numbers))


def question2b():
    numbers = sample(range(1, 51), 5)
    users_numbers = [int(value) for value in input("Enter 5 numbers, separated by spaces: ").split()]
    print("Lottery Numbers:", sorted(numbers))
    print("You matched:", count_matches(numbers, users_numbers), "numbers")


def test_lottery():
    assert count_matches([13, 28, 42, 45, 49], [7, 23, 28, 36, 49]) == 2   # Figure 2-2
    draw = sample(range(1, 51), 5)
    assert len(set(draw)) == 5 and all(1 <= n <= 50 for n in draw)


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "top500_2021.csv")
    except FileNotFoundError:
        print("Unable to open the file top500_2021.csv")
        return None
    years, areas = {}, {}
    cores, rmax_values = [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                name, year, area, total_cores, rmax = line.strip().split(",")
            except ValueError:
                print("Incorrect format for line:", line.strip())
                continue
            try:
                total_cores, rmax = int(total_cores), float(rmax)
            except ValueError:
                print("Unable to convert Total Cores or Rmax on line:", line.strip())
                continue
            cores.append(total_cores)
            rmax_values.append(rmax)
            years[year] = years.get(year, 0) + 1
            areas[area] = areas.get(area, 0) + 1

    fig, ax = plt.subplots(3, 1, figsize=(6, 20))
    fig.suptitle("TOP500 Supercomputers, 2021")
    ax[0].scatter(cores, rmax_values, marker=".")
    ax[0].set_title("Scatter plot of Rmax vs Total Cores")
    ax[0].set_xlabel("Total Cores")
    ax[0].set_ylabel("Rmax (TFlop/s)")
    ax[1].pie(areas.values(), labels=areas.keys(), autopct="%.0f%%")
    ax[1].set_title("Pie Chart of Areas")
    ordered_years = sorted(years)
    ax[2].barh(ordered_years, [years[year] for year in ordered_years])
    ax[2].set_title("Bar Chart of Installation by Year")
    ax[2].set_xlabel("Number of Supercomputers")
    ax[2].set_ylabel("Year")
    fig.savefig(Path(data_folder) / "q3-top500.png")
    return years, areas, len(cores)


# ---------------------------------------------------------------- Question 4

EIRCODE = r"[A-Z]\d{2} [A-Z0-9]{4}"


def is_eircode(value):
    return re.fullmatch(EIRCODE, value) is not None


def test_eircodes():  # Figure 4-1
    assert is_eircode("D02 AF30")
    assert is_eircode("A65 4E2F")
    assert not is_eircode("DN2 F854")
    assert not is_eircode("NHY1 D08")
    assert not is_eircode("L19 9HE")


def question4b(data_folder):
    prices = {}
    with open(Path(data_folder) / "property_prices.txt") as prices_file:
        for line in prices_file:
            result = re.search(rf"\b({EIRCODE}) (\d+)\b", line)
            if result:
                prices[result.group(1)] = int(result.group(2))
    top = max(prices, key=prices.get)
    print("Eircode with Highest Price:", top)
    return top, prices[top]


def question4c(data_folder):
    with open(Path(data_folder) / "property_prices.txt") as prices_file:
        contents = prices_file.read()
    frequencies = {}
    # the County is the first word on each line
    for county in re.findall(r"^([A-Z][a-z]+) ", contents, re.MULTILINE):
        frequencies[county] = frequencies.get(county, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print("County with most properties:", top)
    return top, frequencies[top]


if __name__ == "__main__":
    if "--platonic" in sys.argv:
        question1a()
    elif "--birthdays" in sys.argv:
        question2a()
    elif "--lottery" in sys.argv:
        question2b()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        print(question4b(folder))
        print(question4c(folder))
