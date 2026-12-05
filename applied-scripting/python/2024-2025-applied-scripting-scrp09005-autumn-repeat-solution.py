"""Worked answers: SCRP09005-37758 Applied Scripting, Autumn (repeat) 2024/2025.

Tested against the module's own data files (footballer_data.csv, transfers.log).
Unit tests:          python -m pytest 2024-25-autumn-repeat.py
Programs (Q3, Q4):   python 2024-25-autumn-repeat.py <folder with the data files>
"""
import re
import sys
from pathlib import Path
from random import shuffle
from string import ascii_lowercase

import pytest


# ---------------------------------------------------------------- Question 1

def sum_digits(digits):
    """
    Sum a series of digits.

    Parameters
    ----------
    digits : str
        A string of digits.

    Returns
    -------
    int
        The sum of the digits.
    """
    total = 0
    for digit in digits:
        total += int(digit)
    return total


def calc_luhn_sum(digits):
    """
    Calculate the Luhn sum of a series of digits: every second digit (from the second) is doubled,
    then all the digits of the results are added up.

    Parameters
    ----------
    digits : str
        A string of digits, such as a Canadian Social Insurance Number.

    Returns
    -------
    int
        The Luhn sum.
    """
    doubled = ""
    for index, digit in enumerate(digits):
        doubled += digit if index % 2 == 0 else str(int(digit) * 2)
    return sum_digits(doubled)


def is_valid_sin(sin):
    """
    Validate a Canadian Social Insurance Number: nine digits whose Luhn sum divides evenly by 10.

    Parameters
    ----------
    sin : str
        The SIN to check.

    Returns
    -------
    bool
        True if the SIN is valid, False otherwise.
    """
    return len(sin) == 9 and sin.isdigit() and calc_luhn_sum(sin) % 10 == 0


def test_luhn_sum_50():
    assert calc_luhn_sum("046454286") == 50


def test_luhn_sum_40():
    assert calc_luhn_sum("130692544") == 40


def test_valid_sin():
    assert is_valid_sin("046454286") is True


def test_wrong_check_digit():
    assert is_valid_sin("046454287") is False


def test_too_many_digits():
    assert is_valid_sin("13069254403") is False


def test_not_a_digit():
    assert is_valid_sin("X46454286") is False


# ---------------------------------------------------------------- Question 2

def create_cipher_key():
    shuffled = list(ascii_lowercase)
    shuffle(shuffled)
    return dict(zip(ascii_lowercase, shuffled))


def get_reverse_key(cipher_key):
    return {value: key for key, value in cipher_key.items()}


def encipher(cipher_key, plaintext):
    ciphertext = ""
    for character in plaintext.lower():
        if character in ascii_lowercase:
            ciphertext += cipher_key[character]
    return ciphertext


def alberti_cipher(cipher_key1, cipher_key2, plaintext):
    # Alternates on the position in the plaintext, spaces included, as Figure 2.2 does: in
    # "Hello World" the 'w' is at index 6, so it uses the first key.
    ciphertext = ""
    for index, character in enumerate(plaintext.lower()):
        if character in ascii_lowercase:
            ciphertext += (cipher_key1 if index % 2 == 0 else cipher_key2)[character]
    return ciphertext


KEY1 = dict(zip(ascii_lowercase, "wxdchpzneqatflumvoyskrbjgi"))  # Figures 2.1 and 2.2
KEY2 = dict(zip(ascii_lowercase, "mxhcfridovpnzywatqlgkujebs"))


def test_simple_substitution():
    assert encipher(KEY1, "Hello World") == "nhttubuotc"
    assert encipher(get_reverse_key(KEY1), "nhttubuotc") == "helloworld"
    assert sorted(create_cipher_key().values()) == list(ascii_lowercase)


def test_alberti():
    assert alberti_cipher(KEY1, KEY2, "Hello World") == "nftnubwonc"


def question2b_ii():
    plaintext = input("Enter the message to be enciphered: ")
    print("The ciphertext is:", alberti_cipher(create_cipher_key(), create_cipher_key(), plaintext))


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "footballer_data.csv")
    except FileNotFoundError:
        print("Unable to open the file footballer_data.csv")
        return None
    month_frequencies = {month: 0 for month in range(1, 13)}
    quarter_frequencies = {quarter: 0 for quarter in range(1, 5)}
    games_by_quarter = {quarter: [] for quarter in range(1, 5)}
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                year, month, day, quarter, games = line.strip().split(",")
            except ValueError:
                print("Line is not in a suitable format:", line.strip())
                continue
            month_frequencies[int(month)] += 1
            quarter_frequencies[int(quarter)] += 1
            games_by_quarter[int(quarter)].append(int(games))

    fig, ax = plt.subplots(3, figsize=(10, 30))
    fig.suptitle("Relative Age Effect in Football")
    ax[0].bar(month_frequencies.keys(), month_frequencies.values())
    ax[0].set_xticks(list(month_frequencies.keys()))
    ax[0].set_title("Players by Birth Month")
    ax[0].set_xlabel("Birth Month")
    ax[0].set_ylabel("Number of Players")
    ax[1].pie(quarter_frequencies.values(), labels=quarter_frequencies.keys(), autopct="%.0f%%")
    ax[1].set_title("Players by Birth Quarter")
    ax[2].boxplot(list(games_by_quarter.values()), tick_labels=list(games_by_quarter.keys()))
    ax[2].set_title("Games Played by Birth Quarter")
    ax[2].set_xlabel("Birth Quarter")
    ax[2].set_ylabel("Games Played")
    fig.savefig(Path(data_folder) / "q3-footballers.png")
    return month_frequencies, quarter_frequencies


# ---------------------------------------------------------------- Question 4

STUDENT_ID = r"[A-Z]{1,2}\d{6}[0-9A]"


def is_student_id(value):
    return re.fullmatch(STUDENT_ID, value) is not None


def test_student_ids():  # Fig 4-1
    for valid in ("RL9701428", "H235481A", "XY1234567", "C123456A"):
        assert is_student_id(valid)
    for invalid in ("X123456", "BC123456", "X12345678", "X1234567A", "X123456B"):
        assert not is_student_id(invalid)


def question4b(data_folder):
    amounts = {}
    regex = re.compile(rf"\b({STUDENT_ID}) (\d+)\b")
    with open(Path(data_folder) / "transfers.log") as log:
        for line in log:
            result = regex.search(line)
            if result:
                amounts[result.group(1)] = int(result.group(2))
    student = max(amounts, key=amounts.get)
    print(f"Student with ID {student} had the highest amount transferred {amounts[student]}")
    return student, amounts[student]


def question4c(data_folder):
    with open(Path(data_folder) / "transfers.log") as log:
        contents = log.read()
    faculties = re.findall(rf"^([A-Za-z ]+) {STUDENT_ID}\b", contents, re.MULTILINE)
    frequencies = {}
    for faculty in faculties:
        frequencies[faculty] = frequencies.get(faculty, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print(f"{top} had most students: {frequencies[top]}")
    return top, frequencies[top]


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    print(question3(folder))
    question4b(folder)
    question4c(folder)
