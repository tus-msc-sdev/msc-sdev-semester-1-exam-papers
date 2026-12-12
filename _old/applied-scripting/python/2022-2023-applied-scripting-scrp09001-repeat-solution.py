"""Worked answers: SCRP09001-29426 Applied Scripting, Autumn/Repeat 2022/2023.

Tested against the module's own data files (titanic.csv, taxes.txt).
Unit tests:            python -m pytest 2022-23-repeat.py
Programs (Q3, Q4):     python 2022-23-repeat.py <folder with the data files>
Election (Q2):         python 2022-23-repeat.py --election
"""
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------- Question 1

def is_valid_password(password):
    """
    Validate a password: 8 to 15 characters long (inclusive), with at least one
    uppercase letter, one lowercase letter, one digit and one special
    (non-alphanumeric) character.

    Parameters
    ----------
    password : str
        The password to validate.

    Returns
    -------
    bool
        True if the password is valid, False otherwise.
    """
    if not 8 <= len(password) <= 15:
        return False
    lowercase = uppercase = digit = special = False
    for character in password:
        if character.islower():
            lowercase = True
        elif character.isupper():
            uppercase = True
        elif character.isdigit():
            digit = True
        elif not character.isalnum():
            special = True
    return lowercase and uppercase and digit and special


def question1b():
    while True:
        password = input("Enter a password or q to quit: ")
        if password == "q":
            break
        print("Password is valid" if is_valid_password(password) else "Password is not valid")


# Part (c): in a separate file these start with  from q1_passwords import is_valid_password
def test_valid_password():
    assert is_valid_password("&Now4Something")


def test_invalid_passwords():
    assert not is_valid_password("4Ever!")            # too short
    assert not is_valid_password("2Good2Be4Gotten?")  # 16 characters
    assert not is_valid_password("Secret123")         # no special character
    assert not is_valid_password("OpenSesame!")       # no digit
    assert not is_valid_password("open_sesame123")    # no uppercase letter


# ---------------------------------------------------------------- Question 2

def show_results(results):
    total_votes = sum(results.values())
    print("Total votes:", total_votes)
    for candidate in sorted(results, key=results.get, reverse=True):
        print(f"{candidate}: {results[candidate]} ({results[candidate] / total_votes:.1%})")
    return total_votes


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

    for candidate in sorted(results):
        results[candidate] = int(input(f"Enter number of votes for {candidate}: "))

    print("\nNumber of candidates:", len(results))
    total_votes = show_results(results)

    leader = max(results, key=results.get)
    if results[leader] / total_votes > 0.5:
        print("Winner:", leader)
        return leader
    top_two = sorted(results, key=results.get, reverse=True)[:2]
    print("\nNo majority. Second round:", " and ".join(top_two))
    second_round = {}
    for candidate in sorted(top_two):
        second_round[candidate] = int(input(f"Enter number of votes for {candidate}: "))
    show_results(second_round)
    winner = max(second_round, key=second_round.get)
    print("Winner:", winner)
    return winner


# ---------------------------------------------------------------- Question 3

def question3(data_folder):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(Path(data_folder) / "titanic.csv")
    except FileNotFoundError:
        print("Unable to open the file titanic.csv")
        return None
    ages, fares = [], []
    survived_counts, class_counts = {}, {}
    unconverted = 0
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                age, fare, pclass, survived = line.strip().split(",")
            except ValueError:
                print("Incorrect format for line:", line.strip())
                continue
            try:
                ages.append(int(age))
            except ValueError:
                unconverted += 1   # 263 passengers have no age: skip the age only
            try:
                fares.append(float(fare))
            except ValueError:
                print("Unable to convert fare value:", fare)
            survived_counts[survived] = survived_counts.get(survived, 0) + 1
            class_counts[pclass] = class_counts.get(pclass, 0) + 1
    print("Passengers with no age:", unconverted)

    fig, ax = plt.subplots(2, 2, figsize=(12, 12))
    fig.suptitle("Visualisation of Titanic Passenger Data")
    bins = range(0, max(ages) + 10, 10)
    ax[0, 0].hist(ages, bins, edgecolor="black")
    ax[0, 0].set_xticks(bins)
    ax[0, 0].set_title("Histogram of Passenger Ages")
    ax[0, 0].set_xlabel("Age")
    ax[0, 0].set_ylabel("Number of Passengers")
    ax[0, 1].boxplot(fares, showmeans=True, meanline=True)
    ax[0, 1].set_title("Box Plot of Ticket Fares")
    ax[0, 1].set_ylabel("Ticket Fare (£)")
    ax[1, 0].barh(list(survived_counts.keys()), list(survived_counts.values()))
    ax[1, 0].set_title("Bar Chart of Survival")
    ax[1, 0].set_xlabel("Number of Passengers")
    ax[1, 0].set_ylabel("Survived")
    ax[1, 1].pie(class_counts.values(), labels=class_counts.keys(), autopct="%.0f%%")
    ax[1, 1].set_title("Pie Chart of Passenger Class")
    fig.savefig(Path(data_folder) / "q3-titanic.png")
    return survived_counts, class_counts, len(ages), len(fares)


# ---------------------------------------------------------------- Question 4

TAX_CODE = r"[A-Z]{2}\d{6}[A-Z]"


def is_tax_code(value):
    return re.fullmatch(TAX_CODE, value) is not None


def test_tax_codes():
    assert is_tax_code("AB123456C")
    assert is_tax_code("WT257544D")
    assert not is_tax_code("AB12345C")
    assert not is_tax_code("ab123456c")
    assert not is_tax_code("AB123456")


def question4b(data_folder):
    tax_paid = {}
    regex = re.compile(rf"\b({TAX_CODE}) (?:1A|1B|2|3|4) (\d+(?:\.\d+)?)\b")  # 5 lines have one decimal place
    with open(Path(data_folder) / "taxes.txt") as taxes:
        for line in taxes:
            result = regex.search(line)
            if result:
                tax_paid[result.group(1)] = float(result.group(2))
    top = max(tax_paid, key=tax_paid.get)
    print("Tax Code with the highest amount of Tax Paid:", top, f"({tax_paid[top]:.2f})")
    return top, tax_paid[top]


def question4c(data_folder):
    with open(Path(data_folder) / "taxes.txt") as taxes:
        contents = taxes.read()
    frequencies = {}
    for category in re.findall(rf"\b{TAX_CODE} (1A|1B|2|3|4) \d+(?:\.\d+)?\b", contents):
        frequencies[category] = frequencies.get(category, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print("Tax Category with the most citizens:", top, f"({frequencies[top]} citizens)")
    return top, frequencies


if __name__ == "__main__":
    if "--election" in sys.argv:
        question2()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        question4b(folder)
        question4c(folder)
