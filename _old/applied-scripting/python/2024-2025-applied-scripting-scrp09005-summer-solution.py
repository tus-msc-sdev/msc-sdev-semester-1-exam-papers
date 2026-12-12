"""Worked answers: SCRP09005-37759 Applied Scripting, Summer 2024/2025.

Tested against the module's own data files (net_data.csv, access.log).
Unit tests:            python -m pytest 2024-25-summer.py
Programs (Q1c, Q2-4):  python 2024-25-summer.py <folder with the data files>
"""
import re
import sys
from pathlib import Path
from string import ascii_uppercase
from time import perf_counter

import pytest


# ---------------------------------------------------------------- Question 1

def calc_isbn_check_digit(isbn_digits):
    """
    Calculate the check character of an ISBN-10.

    Parameters
    ----------
    isbn_digits : str
        The first nine digits of the ISBN-10.

    Returns
    -------
    str
        The check character, '0' to '9' or 'X'.
    """
    total = 0
    for position, digit in enumerate(isbn_digits):
        total += int(digit) * (10 - position)
    check_value = 11 - total % 11
    if check_value == 10:
        return "X"
    if check_value == 11:
        return "0"
    return str(check_value)


def is_valid_isbn(isbn):
    """
    Check whether a string is a valid ISBN-10.

    Parameters
    ----------
    isbn : str
        The ISBN-10 to check.

    Returns
    -------
    bool
        True if it has nine digits followed by the correct check character, False otherwise.
    """
    return len(isbn) == 10 and isbn[:9].isdigit() and isbn[9] == calc_isbn_check_digit(isbn[:9])


def test_calc_isbn_check_digit_digit():
    assert calc_isbn_check_digit("030640615") == "2"


def test_calc_isbn_check_digit_x():
    assert calc_isbn_check_digit("567725696") == "X"


def test_calc_isbn_check_digit_zero():
    assert calc_isbn_check_digit("134524298") == "0"


def test_is_valid_isbn_valid():
    assert is_valid_isbn("0306406152") is True


def test_is_valid_isbn_too_long():
    assert is_valid_isbn("10306406152") is False


def test_is_valid_isbn_wrong_check_character():
    assert is_valid_isbn("567725696Y") is False


def question1c():
    start = perf_counter()
    calc_isbn_check_digit("030640615")
    print(f"calc_isbn_check_digit took {perf_counter() - start:.8f} seconds")


# ---------------------------------------------------------------- Question 2

def create_vigenere_table():
    table = {}
    for i in range(26):
        table[ascii_uppercase[i]] = ascii_uppercase[i:] + ascii_uppercase[:i]
    return table


def generate_key_sequence(plaintext, keyword):
    keyword = keyword.upper()
    repeats = len(plaintext) // len(keyword)
    remaining = len(plaintext) % len(keyword)
    return keyword * repeats + keyword[:remaining]


def encipher(plaintext, key_sequence, table):
    ciphertext = ""
    plaintext = plaintext.upper()
    for i in range(len(plaintext)):
        position = ascii_uppercase.index(plaintext[i])
        row = table[key_sequence[i]]
        ciphertext += row[position]
    return ciphertext


def test_vigenere():
    table = create_vigenere_table()
    assert table["B"] == "BCDEFGHIJKLMNOPQRSTUVWXYZA"
    key = generate_key_sequence("LoveConquersHate", "peace")
    assert key == "PEACEPEACEPEACEP"
    assert encipher("LoveConquersHate", key, table).startswith("AS")  # Fig 2.4: L -> A, O -> S


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "net_data.csv")
    except FileNotFoundError:
        print("Unable to open file net_data.csv")
        return None
    events_dict = {}
    duration_list, sPackets_list, rPackets_list = [], [], []
    protocol_dict, event_type_dict = {}, {}
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                minute, protocol, duration, sent, received, event_type = line.strip().split(",")
            except ValueError:
                print(f"Unable to split {line.strip()!r}, skipping")
                continue
            events_dict[minute] = events_dict.get(minute, 0) + 1
            duration_list.append(float(duration))
            sPackets_list.append(float(sent))
            rPackets_list.append(float(received))
            protocol_dict[protocol] = protocol_dict.get(protocol, 0) + 1
            event_type_dict[event_type] = event_type_dict.get(event_type, 0) + 1

    fig, ax = plt.subplots(2, 3, figsize=(15, 12))
    fig.suptitle("Network Data")
    ax[0, 0].plot(list(events_dict.keys()), list(events_dict.values()))
    ax[0, 0].set_title("Events")
    ax[0, 0].set_xlabel("Minute")
    ax[0, 0].set_ylabel("Number of Events")
    bins = [i / 10 for i in range(6)]
    ax[0, 1].hist(duration_list, bins, edgecolor="black")
    ax[0, 1].set_title("Event Duration")
    ax[0, 1].set_xlabel("Time in Seconds")
    ax[0, 1].set_ylabel("Frequency")
    ax[0, 2].pie(event_type_dict.values(), labels=event_type_dict.keys(), autopct="%.0f%%")
    ax[0, 2].set_title("Event Type")
    ax[1, 0].bar(protocol_dict.keys(), protocol_dict.values())
    ax[1, 0].set_title("Protocols")
    ax[1, 0].set_xlabel("Protocol")
    ax[1, 0].set_ylabel("Frequency")
    ax[1, 1].boxplot([sPackets_list, rPackets_list], tick_labels=["Sent", "Received"], showmeans=True, meanline=True)
    ax[1, 1].set_title("Packets: Box Plots")
    ax[1, 1].set_ylabel("Number of Packets")
    ax[1, 2].scatter(sPackets_list, rPackets_list, s=2)
    ax[1, 2].set_title("Packets: Scatter Plot")
    ax[1, 2].set_xlabel("Sent")
    ax[1, 2].set_ylabel("Received")
    fig.savefig(Path(data_folder) / "q3-network-data.png")
    return events_dict, protocol_dict, event_type_dict, len(duration_list)


# ---------------------------------------------------------------- Question 4

FILENAME = r"[\w-]+\.[A-Za-z]{1,4}"


def is_valid_filename(filename):
    return re.fullmatch(FILENAME, filename) is not None


def test_filenames():  # Fig 4-1
    assert is_valid_filename("index.html")
    assert is_valid_filename("favicon.ico")
    assert is_valid_filename("flask_web_app100.py")
    assert not is_valid_filename("home page.htm")
    assert not is_valid_filename("index")
    assert not is_valid_filename("$special.png")


def question4a():
    while True:
        filename = input("Enter the filename or q to quit: ")
        if filename == "q":
            break
        print("Valid Filename" if is_valid_filename(filename) else "Not a valid Filename")


def question4b_i(data_folder):
    amounts = {}
    regex = re.compile(rf"({FILENAME}) \d{{3}} (\d+)")
    with open(Path(data_folder) / "access.log") as log:
        for line in log:
            result = regex.search(line)
            if result:
                amounts[result.group(1)] = int(result.group(2))
    filename = max(amounts, key=amounts.get)
    print(f"Filename {filename} had the highest amount transferred {amounts[filename]} (bytes)")
    return filename, amounts[filename]


def question4b_ii(data_folder):
    with open(Path(data_folder) / "access.log") as log:
        contents = log.read()
    frequencies = {}
    for status in re.findall(rf"{FILENAME} (\d{{3}})", contents):
        frequencies[status] = frequencies.get(status, 0) + 1
    print("Code Frequency")
    for status in sorted(frequencies):
        print(f"{status:6} {frequencies[status]:>6}")
    return frequencies


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    question1c()
    table = create_vigenere_table()
    print(encipher("LoveConquersHate", generate_key_sequence("LoveConquersHate", "PEACE"), table))
    print(question3(folder))
    question4b_i(folder)
    question4b_ii(folder)
