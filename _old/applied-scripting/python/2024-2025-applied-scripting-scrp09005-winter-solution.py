"""Worked answers: SCRP09005-37758 Applied Scripting, Winter 2024/2025.

Tested against the module's own data files. The climbing.csv on Moodle has a fourth column, Gender
(Age,Gender,Height,Arm Span), which the paper's version doesn't: Q3 follows the paper, so to run it on
that file, drop the Gender column first (or split into 4 and ignore it).
Unit tests:          python -m pytest 2024-25-winter.py
Programs (Q2-Q4):    python 2024-25-winter.py <folder with the data files>
"""
import re
import sys
from pathlib import Path
from random import choice, sample
from string import ascii_lowercase

import pytest


# ---------------------------------------------------------------- Question 1

def is_correct_imo_check_digit(imo_digits):
    """
    Check the integrity of an IMO number using its check digit.

    Parameters
    ----------
    imo_digits : str
        The seven digits of the IMO number.

    Returns
    -------
    bool
        True if the check digit is correct, False otherwise.
    """
    total = 0
    for position in range(6):
        total += int(imo_digits[position]) * (7 - position)
    return str(total)[-1] == imo_digits[6]


def is_valid_imo_number(imo_number):
    """
    Check whether a string is a valid IMO number: "IMO" then seven digits with a correct check digit.

    Parameters
    ----------
    imo_number : str
        The IMO number to check.

    Returns
    -------
    bool
        True if the IMO number is valid, False otherwise.
    """
    return (len(imo_number) == 10 and imo_number.startswith("IMO")
            and imo_number[3:].isdigit() and is_correct_imo_check_digit(imo_number[3:]))


def question1b():
    while True:
        imo_number = input("Enter the IMO number or q to quit: ")
        if imo_number == "q":
            break
        print("Valid IMO number" if is_valid_imo_number(imo_number) else "Not a valid IMO number")


def test_check_digit_correct():
    assert is_correct_imo_check_digit("9074729") is True


def test_check_digit_wrong():
    assert is_correct_imo_check_digit("9074728") is False


def test_valid_imo_number():
    assert is_valid_imo_number("IMO9074729") is True


def test_wrong_check_digit():
    assert is_valid_imo_number("IMO9074728") is False


def test_too_many_digits():
    assert is_valid_imo_number("IMO19074729") is False


def test_wrong_letters():
    assert is_valid_imo_number("INO9074729") is False


# ---------------------------------------------------------------- Question 2

def get_percent_letter_frequencies(filename):
    with open(filename, encoding="utf-8") as text_file:
        contents = text_file.read().lower()
    counts = {letter: contents.count(letter) for letter in ascii_lowercase}
    total = sum(counts.values())
    return {letter: 100 * counts[letter] / total for letter in ascii_lowercase}


def create_homophonic_cipher_key(frequencies):
    digit_pairs = [f"{i:02}" for i in range(100)]
    cipher_key = {}
    for letter, frequency in frequencies.items():
        cipher_key[letter] = sample(digit_pairs, max(1, int(frequency)))
        for pair in cipher_key[letter]:
            digit_pairs.remove(pair)
    return cipher_key


def homophonic_encipher(plaintext, cipher_key):
    ciphertext = ""
    for character in plaintext.lower():
        if character in ascii_lowercase:
            ciphertext += choice(cipher_key[character]) + " "
    return ciphertext


def test_homophonic_cipher(tmp_path):
    text = tmp_path / "text.txt"
    text.write_text("Hello World, the quick brown fox jumps over the lazy dog " * 20)
    frequencies = get_percent_letter_frequencies(text)
    assert sum(frequencies.values()) == pytest.approx(100)
    key = create_homophonic_cipher_key(frequencies)
    used = [pair for pairs in key.values() for pair in pairs]
    assert len(used) == len(set(used)) <= 100  # no digit pair is used for two letters
    ciphertext = homophonic_encipher("Hello World", key).split()
    assert len(ciphertext) == 10
    assert all(pair in key[letter] for pair, letter in zip(ciphertext, "helloworld"))


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "climbing.csv")
    except FileNotFoundError:
        print("Unable to open the file climbing.csv")
        return None
    ages, heights, arm_spans, ape_indexes = [], [], [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                age, height, arm_span = line.strip().split(",")
            except ValueError:
                print("Line is not in a suitable format:", line.strip())
                continue
            height, arm_span = float(height), float(arm_span)
            ages.append(int(age))
            heights.append(height)
            arm_spans.append(arm_span)
            ape_indexes.append(arm_span / height)

    fig, ax = plt.subplots(3, figsize=(10, 30))
    fig.suptitle("Rock Climbers")
    ax[0].scatter(heights, arm_spans, s=5)
    ax[0].set_title("Arm Span vs Height")
    ax[0].set_xlabel("Height (inches)")
    ax[0].set_ylabel("Arm Span (inches)")
    ax[1].boxplot(ape_indexes)
    ax[1].set_title("Ape Index")
    ax[1].set_ylabel("Arm span / height")
    bins = range(0, max(ages) + 10, 10)
    ax[2].hist(ages, bins, edgecolor="black")
    ax[2].set_title("Ages of Climbers")
    ax[2].set_xlabel("Age (years)")
    ax[2].set_ylabel("Number of climbers")
    fig.savefig(Path(data_folder) / "q3-climbers.png")
    return len(ages)


# ---------------------------------------------------------------- Question 4

NHI = r"[A-Z]{3}\d{2}(?:\d{2}|[A-Z]{2})"


def is_nhi_number(value):
    return re.fullmatch(NHI, value) is not None


def test_nhi_numbers():  # Fig 4-1
    assert is_nhi_number("HLN93AX")
    assert is_nhi_number("WZX8463")
    assert not is_nhi_number("QWE58P9")
    assert not is_nhi_number("QW589PE")
    assert not is_nhi_number("SDF34H")


def question4b(data_folder):
    charges = {}
    with open(Path(data_folder) / "medical_charges.txt", encoding="utf-8") as data_file:
        for line in data_file:
            # The paper says two decimal places, but the data file has one charge with five (51194.55914).
            match = re.search(rf"\b({NHI}) (\d+(?:\.\d+)?)", line)
            if match:
                charges[match.group(1)] = float(match.group(2))
    highest = max(charges, key=charges.get)
    print(f"Patient with NHI Number {highest} had the highest charge {charges[highest]:.2f}")
    return highest, charges[highest]


def question4c(data_folder):
    with open(Path(data_folder) / "medical_charges.txt", encoding="utf-8") as data_file:
        contents = data_file.read()
    regions = re.findall(r"\d ([A-Z][A-Za-z -]*[A-Za-z])[ \t]*$", contents, re.MULTILINE)
    frequencies = {}
    for region in regions:
        frequencies[region] = frequencies.get(region, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print(f"Region {top} had most patients: {frequencies[top]}")
    return top, frequencies[top]


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    print(question3(folder), "climbers")
    question4b(folder)
    question4c(folder)
