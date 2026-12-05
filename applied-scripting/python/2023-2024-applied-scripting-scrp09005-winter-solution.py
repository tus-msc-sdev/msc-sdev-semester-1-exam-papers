"""Worked answers: SCRP09005-37758 Applied Scripting, Winter 2023/2024.

Tested against the module's own data files (happiness.csv, earthquakes.log).
Unit tests:            python -m pytest 2023-24-winter.py
Programs (Q3, Q4):     python 2023-24-winter.py <folder with the data files>
Birthdays (Q2):        python 2023-24-winter.py --birthdays
"""
import datetime
import re
import shelve
import sys
from pathlib import Path
from string import ascii_lowercase

import pytest


# ---------------------------------------------------------------- Question 1

def is_pangram(phrase):
    """
    Check whether a phrase uses every letter of the alphabet at least once.

    Parameters
    ----------
    phrase : str
        The phrase to check.

    Returns
    -------
    bool
        True if the phrase is a pangram, False otherwise.
    """
    phrase = phrase.lower()
    for letter in ascii_lowercase:
        if letter not in phrase:
            return False
    return True


def is_palindrome(phrase, perfect=False):
    """
    Check whether a word or phrase reads the same backwards as forwards, ignoring case.

    Parameters
    ----------
    phrase : str
        The word or phrase to check.
    perfect : bool, optional
        True to include spaces and punctuation (a perfect palindrome), False to ignore them.
        The default is False.

    Returns
    -------
    bool
        True if the phrase is a palindrome, False otherwise.
    """
    phrase = phrase.lower()
    if not perfect:
        phrase = "".join(character for character in phrase if character.isalpha())
    return phrase == phrase[::-1]


def question1b():
    while True:
        phrase = input("\nEnter a word or phrase, or q to quit: ")
        if phrase == "q":
            break
        if is_palindrome(phrase, True):
            print("This is a perfect palindrome")
        elif is_palindrome(phrase):
            print("This is a palindrome")
        else:
            print("This is not a palindrome")
        print("This is a pangram" if is_pangram(phrase) else "This is not a pangram")


def test_pangram():
    assert is_pangram("The quick brown fox jumps over a lazy dog") is True


def test_not_a_pangram():
    assert is_pangram("The quick brown fox jumps over a dog") is False


def test_perfect_palindrome():
    assert is_palindrome("Rats live on no evil star", True) is True


def test_not_a_perfect_palindrome():
    assert is_palindrome("A man, a plan, a canal - Panama!", True) is False


def test_palindrome():
    assert is_palindrome("A man, a plan, a canal - Panama!", False) is True


def test_palindrome_by_default():
    assert is_palindrome("A man, a plan, a canal - Panama!") is True


# ---------------------------------------------------------------- Question 2

def next_birthday(date_of_birth, today):
    """The next birthday on or after today, the days until it, and the age then."""
    birthday = date_of_birth.replace(year=today.year)
    if birthday < today:
        birthday = birthday.replace(year=today.year + 1)
    return birthday, (birthday - today).days, birthday.year - date_of_birth.year
    # (A 29 February birthday needs care: replace() fails in other years.)


def test_next_birthday():  # Fig 2-1, run on 11 May 2023
    today = datetime.date(2023, 5, 11)
    assert next_birthday(datetime.date(1963, 9, 10), today) == (datetime.date(2023, 9, 10), 122, 60)
    assert next_birthday(datetime.date(2000, 12, 7), today) == (datetime.date(2023, 12, 7), 210, 23)
    assert next_birthday(datetime.date(1998, 5, 8), today) == (datetime.date(2024, 5, 8), 363, 26)
    assert next_birthday(datetime.date(1993, 3, 15), today) == (datetime.date(2024, 3, 15), 309, 31)


def question2(shelve_name="birthdays"):
    with shelve.open(shelve_name) as birthdays:
        while True:
            choice = input("\n[A]dd [R]emove [D]isplay [C]lear [Q]uit: ").strip().lower()
            if choice == "a":
                name = input("Enter the person's name: ")
                if name in birthdays:
                    print("The name already exists in the system")
                    continue
                date_string = input("Enter the date of birth in the form dd/mm/YYYY: ")
                birthdays[name] = datetime.datetime.strptime(date_string, "%d/%m/%Y").date()
                print("Added", name, "with Date of Birth", date_string)
            elif choice == "r":
                name = input("Enter the person's name: ")
                if name not in birthdays:
                    print("The name does not exist in the system")
                    continue
                del birthdays[name]
                print("Removed", name)
            elif choice == "d":
                if not birthdays:
                    print("No birthdays stored")
                    continue
                today = datetime.date.today()
                print(f"{'Name':10}{'Next birthday':>14}{'Days until birthday':>22}{'Age next birthday':>20}")
                for name in sorted(birthdays):
                    birthday, days, age = next_birthday(birthdays[name], today)
                    print(f"{name:10}{birthday.strftime('%d/%m/%Y'):>14}{days:>22}{age:>20}")
            elif choice == "c":
                birthdays.clear()
                print("Deleted all entries")
            elif choice == "q":
                print("Goodbye")
                break


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "happiness.csv")
    except FileNotFoundError:
        print("Unable to open the file happiness.csv")
        return None
    region_counts, region_totals = {}, {}
    happiness_list, economy_list = [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                country, region, happiness, economy = line.strip().split(",")
            except ValueError:
                print("Line is not in a suitable format:", line.strip())
                continue
            happiness = float(happiness)
            region_counts[region] = region_counts.get(region, 0) + 1
            region_totals[region] = region_totals.get(region, 0) + happiness
            happiness_list.append(happiness)
            economy_list.append(float(economy))
    region_averages = {region: region_totals[region] / region_counts[region] for region in sorted(region_counts)}

    fig, ax = plt.subplots(3, 1, figsize=(10, 30))
    fig.suptitle("World Happiness Report")
    bins = range(0, 10)
    ax[0].hist(happiness_list, bins, edgecolor="black")
    ax[0].set_xticks(bins)
    ax[0].set_title("Histogram of Happiness Scores")
    ax[0].set_xlabel("Happiness Score")
    ax[0].set_ylabel("Number of countries")
    ax[1].scatter(economy_list, happiness_list, marker=".")
    ax[1].set_title("Happiness vs Economy")
    ax[1].set_xlabel("Economy Score")
    ax[1].set_ylabel("Happiness Score")
    ax[2].barh(list(region_averages.keys()), list(region_averages.values()))
    ax[2].set_title("Average Happiness by Region")
    ax[2].set_xlabel("Average Happiness Score")
    fig.tight_layout()
    fig.savefig(Path(data_folder) / "q3-happiness.png")
    return region_averages


# ---------------------------------------------------------------- Question 4

QUAKE_ID = r"[a-z]{2}\d{4}[0-9a-z]*"


def is_earthquake_id(value):
    return re.fullmatch(QUAKE_ID, value) is not None


def test_earthquake_ids():  # Fig 4-1
    assert is_earthquake_id("ak0235spcjeq")
    assert is_earthquake_id("ci40220079")
    assert not is_earthquake_id("usd000jl9q")
    assert not is_earthquake_id("k0235so11nd")
    assert not is_earthquake_id("ci402")


def question4b(data_folder):
    earthquakes = {}
    regex = re.compile(rf" (\d+(?:\.\d+)?) ({QUAKE_ID}) ")
    with open(Path(data_folder) / "earthquakes.log") as log:
        for line in log:
            result = regex.search(line)
            if result:
                earthquakes[result.group(2)] = float(result.group(1))
    strongest = max(earthquakes, key=earthquakes.get)
    print(f"Earthquake ID with the highest magnitude: {strongest} with Magnitude {earthquakes[strongest]}")
    return strongest, earthquakes[strongest]


def question4c(data_folder):
    with open(Path(data_folder) / "earthquakes.log") as log:
        contents = log.read()
    locations = re.findall(rf" {QUAKE_ID} ([A-Za-z -]+?)[ \t]*$", contents, re.MULTILINE)
    frequencies = {}
    for location in locations:
        frequencies[location] = frequencies.get(location, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print(f"Location with most earthquakes: {top} with {frequencies[top]} earthquakes")
    return top, frequencies[top]


if __name__ == "__main__":
    if "--birthdays" in sys.argv:
        question2()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        question4b(folder)
        question4c(folder)
