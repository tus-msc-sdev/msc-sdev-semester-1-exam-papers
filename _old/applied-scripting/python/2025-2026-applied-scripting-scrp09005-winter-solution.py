"""Worked answers: SCRP09005-37758 Applied Scripting, Winter 2025/2026.

Tested against the module's own data files (bike_rentals.csv, payroll.txt).
Run the doctests and unit tests with:  python -m pytest --doctest-modules 2025-26-winter.py
Run the programs (Q3 and Q4) with:     python 2025-26-winter.py <folder with the data files>
"""
import re
import sys
from pathlib import Path
from random import choice, shuffle
from time import perf_counter

import pytest


# ---------------------------------------------------------------- Question 1

def calc_issn_check_character(issn_digits):
    """
    Calculate the check character for an ISSN.

    Parameters
    ----------
    issn_digits : str
        The first seven digits of an ISSN.

    Returns
    -------
    str
        The check character, '0' to '9' or 'X'.

    Examples
    --------
    >>> calc_issn_check_character("0378595")
    '5'
    >>> calc_issn_check_character("0028086")
    '0'
    >>> calc_issn_check_character("2434561")
    'X'
    """
    total = 0
    for position, digit in enumerate(issn_digits):
        total += int(digit) * (8 - position)
    check_value = 11 - total % 11
    if check_value == 10:
        return "X"
    if check_value == 11:
        return "0"
    return str(check_value)


def is_valid_issn(issn):
    return len(issn) == 8 and issn[:7].isdigit() and issn[7] == calc_issn_check_character(issn[:7])


def test_valid_issn():
    assert is_valid_issn("03785955")


def test_incorrect_check_character():
    assert not is_valid_issn("13785955")


def test_too_few_characters():
    assert not is_valid_issn("0378595")


def test_too_many_characters():
    assert not is_valid_issn("037859555")


def test_invalid_character():
    assert not is_valid_issn("A3785955")


def convert_euro_to_gbp(rate, amount_eur=1):
    return rate * amount_eur


def test_default_euro_amount():
    assert convert_euro_to_gbp(1) == 1


def test_decimal_result():
    assert convert_euro_to_gbp(0.87, 0.1) == pytest.approx(0.087)


# ---------------------------------------------------------------- Question 2

def allocate_receivers1(names):
    shuffle(names)
    allocation = {}
    for index, name in enumerate(names[:-1]):
        allocation[name] = names[index + 1]
    allocation[names[-1]] = names[0]
    return allocation


def is_valid_allocation(allocation):
    for giver, receiver in allocation.items():
        if giver == receiver:
            return False
    return True


def allocate_receivers2(names):
    while True:
        recipients = names.copy()
        shuffle(recipients)
        allocation = {}
        for giver, receiver in zip(names, recipients):
            allocation[giver] = receiver
        if is_valid_allocation(allocation):
            return allocation


def allocate_receivers3(names):
    # The paper's steps for Part (c) continue overleaf; this follows the official solution's approach:
    # each giver picks at random from the people not yet chosen (and not themselves), starting again
    # if the last giver is left with nobody.
    while True:
        allocation = {}
        for giver in names:
            possible = [name for name in names if name != giver and name not in allocation.values()]
            if not possible:
                break  # dead end: start again
            allocation[giver] = choice(possible)
        else:
            return allocation


def time_allocation_function(allocator, names, reps=1000):
    start = perf_counter()
    for _ in range(reps):
        allocator(names)
    return perf_counter() - start


def test_allocations_give_everyone_one_gift():
    names = ["Ashok", "Bláthnaid", "Carla", "Dawid"]
    for allocator in (allocate_receivers1, allocate_receivers2, allocate_receivers3):
        for _ in range(200):
            allocation = allocator(names.copy())
            assert sorted(allocation) == sorted(names)
            assert sorted(allocation.values()) == sorted(names)
            assert is_valid_allocation(allocation)


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "bike_rentals.csv")
    except FileNotFoundError:
        print("File bike_rentals.csv not found.")
        return None
    season_totals, month_totals, day_totals = {}, {}, {}
    day_counts = {}
    temps, rentals_list = [], []
    with data_file:
        data_file.readline()  # column headings
        for line in data_file:
            try:
                season, month, day, temp, rentals = line.strip().split(",")
            except ValueError:
                print(f"Skipping badly formatted line: {line.strip()!r}")
                continue
            rentals = int(rentals)
            temps.append(float(temp))
            rentals_list.append(rentals)
            season_totals[season] = season_totals.get(season, 0) + rentals
            month_totals[month] = month_totals.get(month, 0) + rentals
            day_totals[day] = day_totals.get(day, 0) + rentals
            day_counts[day] = day_counts.get(day, 0) + 1
    day_averages = {day: day_totals[day] / day_counts[day] for day in day_totals}

    fig, ax = plt.subplots(3, 2, figsize=(13, 15))
    fig.suptitle("Daily Bike Rentals")
    ax[0, 0].pie(season_totals.values(), labels=season_totals.keys(), autopct="%.1f%%")
    ax[0, 0].set_title("Total Rentals by Season")
    ax[0, 1].bar(day_averages.keys(), day_averages.values())
    ax[0, 1].set_title("Average Rentals by Day of the Week")
    ax[0, 1].set_ylabel("Average Rentals")
    ax[1, 0].scatter(temps, rentals_list, s=5)
    ax[1, 0].set_title("Bike Rentals vs Temperature")
    ax[1, 0].set_xlabel("Temperature (°C)")
    ax[1, 0].set_ylabel("Rentals")
    ax[1, 1].boxplot(rentals_list, tick_labels=["All days"], showmeans=True)
    ax[1, 1].set_title("Daily Bike Rentals")
    ax[1, 1].set_ylabel("Rentals")
    bins = list(range(0, max(rentals_list) + 1000, 1000))
    ax[2, 0].hist(rentals_list, bins, edgecolor="black")
    ax[2, 0].set_title("Histogram of Daily Rentals")
    ax[2, 0].set_xlabel("Rentals")
    ax[2, 0].set_ylabel("Number of days")
    ax[2, 1].plot(month_totals.keys(), month_totals.values())
    ax[2, 1].set_title("Total Rentals per Month")
    ax[2, 1].set_xlabel("Month")
    ax[2, 1].set_ylabel("Total Rentals")
    fig.savefig(Path(data_folder) / "q3-bike-rentals.png")
    return season_totals, day_totals, day_counts, month_totals


# ---------------------------------------------------------------- Question 4

def service_number_version(service_number):
    if re.fullmatch(r"[A-Z]\d{5}", service_number):
        return "Up to 1960"
    if re.fullmatch(r"\d{9}", service_number):
        return "1960-1990"
    if re.fullmatch(r"[A-Z]\d{8}", service_number):
        return "Since 1990s"
    return "Not valid"


def test_service_number_versions():
    assert service_number_version("W14315") == "Up to 1960"
    assert service_number_version("429880183") == "1960-1990"
    assert service_number_version("J50958705") == "Since 1990s"
    assert service_number_version("CK5095870") == "Not valid"


def question4b(data_folder):
    salaries = {}
    with open(Path(data_folder) / "payroll.txt", encoding="utf-8") as payroll:
        for line in payroll:
            # A Service Number is a whole word of either format; the salary is the number after it.
            # Some salaries have only one decimal place (66385.9), so don't insist on two.
            match = re.search(r"\b([A-Z]\d{5}|[A-Z]\d{8}|\d{9})\s+(\d+(?:\.\d+)?)\b", line)
            if match:
                salaries[match.group(1)] = float(match.group(2))
    highest = max(salaries, key=salaries.get)
    print(f"Service Number with highest salary: {highest}")
    print(f"Salary: {salaries[highest]:.2f}")
    return highest, salaries[highest]


def question4c(data_folder):
    with open(Path(data_folder) / "payroll.txt", encoding="utf-8") as payroll:
        contents = payroll.read()
    provinces = re.findall(r"\d\s+([A-Za-z][A-Za-z ]*[A-Za-z])\s*$", contents, re.MULTILINE)
    counts = {}
    for province in provinces:
        counts[province] = counts.get(province, 0) + 1
    top = max(counts, key=counts.get)
    print(f"Province with most Service personnel: {top}")
    print(f"Number of personnel: {counts[top]}")
    return top, counts[top]


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    names = ["Ashok", "Bláthnaid", "Carla", "Dawid"]
    for allocator in (allocate_receivers1, allocate_receivers2, allocate_receivers3):
        print(f"time_allocation_function({allocator.__name__},names,reps=1000)={time_allocation_function(allocator, names):.5f}")
    question3(folder)
    question4b(folder)
    question4c(folder)
