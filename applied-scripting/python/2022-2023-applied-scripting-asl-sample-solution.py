"""Worked answers: SCRP09001-29426 Applied Scripting Languages, Sample Exam 2022/2023.

Tested against the module's own data files (air_pollution.csv, property_prices.txt).
Unit tests:            python -m pytest 2022-23-sample.py
Programs (Q3, Q4):     python 2022-23-sample.py <folder with the data files>
Interactive parts:     python 2022-23-sample.py --cipher | --lottery
"""
import random
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------- Question 1

def ascii_encipher(plaintext):
    """
    Encipher a message using the ASCII Cipher.

    Parameters
    ----------
    plaintext : str
        The message to be enciphered.

    Returns
    -------
    str
        The ASCII code of each character, separated by spaces.
    """
    return " ".join(str(ord(character)) for character in plaintext)


def ascii_decipher(ciphertext):
    """
    Decipher a message enciphered with the ASCII Cipher.

    Parameters
    ----------
    ciphertext : str
        ASCII codes separated by spaces.

    Returns
    -------
    str
        The deciphered message.
    """
    return "".join(chr(int(code)) for code in ciphertext.split())


def question1b():
    while True:
        choice = input("[E]ncipher [D]ecipher or [Q]uit: ").strip().lower()
        if choice.startswith("e"):
            print("The enciphered message is:", ascii_encipher(input("Enter the message to be enciphered: ")))
        elif choice.startswith("d"):
            print("The original message is:", ascii_decipher(input("Enter the ciphertext to be deciphered: ")))
        elif choice.startswith("q"):
            break
        else:
            print("Invalid option")


def test_encipher():
    assert ascii_encipher("Hello!") == "72 101 108 108 111 33"


def test_decipher():
    assert ascii_decipher("72 101 108 108 111 33") == "Hello!"


# Part (c)(ii), in the test file:
#   if __name__ == "__main__":
#       pytest.main([__file__, "-v"])


# ---------------------------------------------------------------- Question 2

def simulate_lottery_draw():
    return sorted(random.sample(range(1, 53), 6))


def are_distinct(numbers):
    return len(set(numbers)) == len(numbers)


def count_matches(winning_numbers, players_numbers):
    return sum(1 for number in set(players_numbers) if number in winning_numbers)


def question2c():
    winning_numbers = simulate_lottery_draw()
    print("Winning numbers are:", winning_numbers)
    print("Winning numbers are distinct" if are_distinct(winning_numbers) else "Winning numbers are not distinct")
    players_numbers = [int(number) for number in input("Enter your 6 numbers, separated by spaces: ").split()]
    print("Your numbers are distinct" if are_distinct(players_numbers) else "Your numbers are not distinct")
    print("You matched", count_matches(winning_numbers, players_numbers), "numbers")


def test_lottery_draw_covers_1_to_52():
    draws = [simulate_lottery_draw() for _ in range(3000)]
    assert all(len(draw) == 6 and are_distinct(draw) and draw == sorted(draw) for draw in draws)
    assert {n for draw in draws for n in draw} == set(range(1, 53))


def test_are_distinct():
    assert are_distinct([1, 2, 3, 4, 5, 6])
    assert not are_distinct([1, 2, 3, 4, 5, 5])
    assert count_matches([3, 9, 17, 25, 40, 52], [9, 10, 25, 30, 40, 51]) == 3


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "air_pollution.csv")
    except FileNotFoundError:
        print("Unable to open the file air_pollution.csv")
        return None
    pm10_list, pm25_list, populations = [], [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                city, pm10, pm25, population = line.strip().split(",")
            except ValueError:
                print("Line in invalid format:", line.strip())
                continue
            try:
                pm10, pm25, population = float(pm10), float(pm25), int(population)
            except ValueError:
                print("Unable to convert a value on line:", line.strip())
                continue
            pm10_list.append(pm10)
            pm25_list.append(pm25)
            populations.append(population)

    fig, ax = plt.subplots(2, 1, figsize=(10, 12))
    fig.suptitle("Visualising Air Pollution")
    # bins wide enough for the biggest city (Santiago, 6.5 million)
    bins = range(0, max(populations) + 500000, 500000)
    ax[0].hist(populations, bins, edgecolor="black")
    ax[0].set_title("Histogram of City Populations")
    ax[0].set_xlabel("Population")
    ax[0].set_ylabel("Number of Cities")
    ax[1].scatter(pm10_list, pm25_list, marker=".")
    ax[1].set_title("Scatter plot of pm25 vs pm10")
    ax[1].set_xlabel("pm10")
    ax[1].set_ylabel("pm25")
    fig.savefig(Path(data_folder) / "q3-air-pollution.png")
    return len(populations), sum(1 for p in populations if p >= 600000)


# ---------------------------------------------------------------- Question 4

EIRCODE = r"[A-Z]\d{2} [A-Z0-9]{4}"


def is_eircode(value):
    return re.fullmatch(EIRCODE, value) is not None


def test_eircodes():
    assert is_eircode("D12 AF30")
    assert is_eircode("N91 Y7D6")
    assert not is_eircode("D12AF30")
    assert not is_eircode("DN2 F854")


def question4b(data_folder):
    prices = {}
    with open(Path(data_folder) / "property_prices.txt") as prices_file:
        for line in prices_file:
            result = re.search(rf"\b({EIRCODE}) (\d+)$", line.strip())
            if result:
                prices[result.group(1)] = int(result.group(2))
    top = max(prices, key=prices.get)
    print("Eircode with Highest Price:", top)
    return top


def question4c(data_folder):
    with open(Path(data_folder) / "property_prices.txt") as prices_file:
        contents = prices_file.read()
    frequencies = {}
    for county in re.findall(rf"^([A-Z][a-z]+) .* {EIRCODE} \d+$", contents, re.MULTILINE):
        frequencies[county] = frequencies.get(county, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print("County with most properties:", top)
    return top, frequencies[top]


if __name__ == "__main__":
    if "--cipher" in sys.argv:
        question1b()
    elif "--lottery" in sys.argv:
        question2c()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        question4b(folder)
        print(question4c(folder))
