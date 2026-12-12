"""Worked answers: SCRP09001-29426 Applied Scripting, Winter 2022/2023.

Tested against the module's own data files (insurance.csv, flights.txt).
Unit tests:            python -m pytest 2022-23-winter.py
Programs (Q3, Q4):     python 2022-23-winter.py <folder with the data files>
Election (Q2):         python 2022-23-winter.py --election
"""
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------- Question 1

def is_valid_username(username):
    """
    Validate a username: it can't contain "Admin", can't be longer than 15 characters,
    and contains only letters, digits and/or underscores.

    Parameters
    ----------
    username : str
        The username to validate.

    Returns
    -------
    bool
        True if the username is valid, False otherwise.
    """
    if "Admin" in username or len(username) > 15:
        return False
    for character in username:
        if not (character.isalpha() or character.isdigit() or character == "_"):
            return False
    return True


def question1b():
    while True:
        username = input("Enter a username or q to quit: ")
        if username == "q":
            break
        print("Username is valid" if is_valid_username(username) else "Username is not valid")


# Part (c): in a separate file these start with  from q1_usernames import is_valid_username
def test_valid_usernames():
    assert is_valid_username("jbloggs")
    assert is_valid_username("Bloggs2022")
    assert is_valid_username("Joe_Bloggs1990")


def test_invalid_usernames():
    assert not is_valid_username("MyAdmin")
    assert not is_valid_username("Oscar_Fingal_OFlahertie_Wills_Wilde")
    assert not is_valid_username("Grace_O'Malley")


# ---------------------------------------------------------------- Question 2

def question2():
    results = {}
    while True:
        candidate = input("Enter candidate's name or q to continue: ")
        if candidate == "q":
            break
        if candidate in results:
            print("Candidate already included")
        else:
            results[candidate] = 0
    if not results:
        print("No candidates entered, quitting")
        sys.exit()

    round_number = 1
    eliminated = []
    while True:
        print(f"\nRound {round_number}: {len(results)} candidates")
        for candidate in sorted(results):
            results[candidate] = int(input(f"Enter number of votes for {candidate}: "))
        total_votes = sum(results.values())
        print("Total votes:", total_votes)
        for candidate in sorted(results, key=results.get, reverse=True):
            print(f"{candidate}: {results[candidate]} ({results[candidate] / total_votes:.1%})")
        leader = max(results, key=results.get)
        if results[leader] / total_votes > 0.5:
            break
        loser = min(results, key=results.get)
        print("Eliminating candidate with fewest votes:", loser)
        del results[loser]
        eliminated.append((round_number, loser))
        round_number += 1

    print("\nWinner:", leader)
    for round_eliminated, candidate in eliminated:
        print(f"Eliminated in round {round_eliminated}: {candidate}")


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "insurance.csv")
    except FileNotFoundError:
        print("Unable to open the file insurance.csv")
        return None
    ages, charges = [], []
    smokers, regions = {}, {}
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                age, smoker, region, charge = line.strip().split(",")
            except ValueError:
                print("Incorrect format for line:", line.strip())
                continue
            try:
                ages.append(int(age))
                charges.append(float(charge))
            except ValueError:
                print("Unable to convert a value on line:", line.strip())
                continue
            smokers[smoker] = smokers.get(smoker, 0) + 1
            regions[region] = regions.get(region, 0) + 1

    fig, ax = plt.subplots(2, 2, figsize=(12, 12))
    fig.suptitle("Visualisation of Insurance Customer Data")
    bins = range(0, max(ages) + 10, 10)
    ax[0, 0].hist(ages, bins, edgecolor="black")
    ax[0, 0].set_xticks(bins)
    ax[0, 0].set_title("Histogram of Customer Ages")
    ax[0, 0].set_xlabel("Age")
    ax[0, 0].set_ylabel("Number of Customers")
    ax[0, 1].boxplot(charges, showmeans=True, meanline=True)  # the median line is drawn anyway
    ax[0, 1].set_title("Box Plot of Charges")
    ax[0, 1].set_ylabel("Charges ($)")
    ax[1, 0].barh(list(smokers.keys()), list(smokers.values()))
    ax[1, 0].set_title("Smokers and Non-Smokers")
    ax[1, 0].set_xlabel("Number of Customers")
    ax[1, 0].set_ylabel("Smoker")
    ax[1, 1].pie(regions.values(), labels=regions.keys(), autopct="%.0f%%")
    ax[1, 1].set_title("Customers by Region")
    fig.savefig(Path(data_folder) / "q3-insurance.png")
    return smokers, regions, len(ages)


# ---------------------------------------------------------------- Question 4

TAIL_NUMBER = r"N\d{1,5}[A-Z]{0,4}"


def is_tail_number(value):
    return re.fullmatch(TAIL_NUMBER, value) is not None


def test_tail_numbers():
    assert is_tail_number("N12345AB")
    assert is_tail_number("N754")
    assert not is_tail_number("N123456")
    assert not is_tail_number("N12ABCDE")
    assert not is_tail_number("X12345")


def question4b(data_folder):
    distances = {}
    regex = re.compile(rf"\b({TAIL_NUMBER}) [A-Z]{{3}} (\d+)\b")
    with open(Path(data_folder) / "flights.txt") as flights:
        for line in flights:
            result = regex.search(line)
            if result:
                distances[result.group(1)] = int(result.group(2))
    furthest = max(distances, key=distances.get)
    print("Aircraft with greatest distance:", furthest, f"({distances[furthest]} miles)")
    return furthest, distances[furthest]


def question4c(data_folder):
    with open(Path(data_folder) / "flights.txt") as flights:
        contents = flights.read()
    frequencies = {}
    for airline in re.findall(rf"^([A-Z0-9]{{2}}) {TAIL_NUMBER}\b", contents, re.MULTILINE):
        frequencies[airline] = frequencies.get(airline, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print("Airline with most flights:", top, f"({frequencies[top]} flights)")
    return top, frequencies[top]


if __name__ == "__main__":
    if "--election" in sys.argv:
        question2()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        question4b(folder)
        question4c(folder)
