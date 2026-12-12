"""Worked answers: SCRP09005-37758 Applied Scripting, Autumn (repeat) 2023/2024.

Tested against the module's own data files (hosting_data.csv, exceeded_quota.log).
Unit tests:             python -m pytest 2023-24-repeat.py
Programs (Q3, Q4):      python 2023-24-repeat.py <folder with the data files>
Subscriptions (Q2):     python 2023-24-repeat.py --subscriptions
"""
import datetime
import re
import shelve
import sys
from pathlib import Path

import pytest


# ---------------------------------------------------------------- Question 1

def mk_email_address(fullname, new_format=True):
    """
    Generate a staff email address.

    Parameters
    ----------
    fullname : str
        The person's full name, "Firstname Lastname".
    new_format : bool, optional
        True for firstname.lastname@tus.ie, False for the old flastname@ait.ie. The default is True.

    Returns
    -------
    str
        The email address.
    """
    firstname, lastname = fullname.lower().split(maxsplit=1)
    if new_format:
        return f"{firstname}.{lastname}@tus.ie"
    return f"{firstname[0]}{lastname}@ait.ie"


def prepare_fullname(fullname):
    """
    Replace any spaces in the last name with hyphens.

    Parameters
    ----------
    fullname : str
        The full name, "Firstname Lastname", where the last name may contain spaces.

    Returns
    -------
    str
        The full name with the last name's spaces replaced by hyphens.
    """
    firstname, lastname = fullname.split(maxsplit=1)
    return firstname + " " + lastname.replace(" ", "-")


def question1b():
    while True:
        fullname = input("Enter the name in the format firstname lastname: ")
        new_format = input("Use new email format, y/n? ").strip().lower() == "y"
        print("Email address is:", mk_email_address(prepare_fullname(fullname), new_format))
        if input("Create another, y/n? ").strip().lower() != "y":
            break


def test_new_format():
    assert mk_email_address("Sam Bloggs", True) == "sam.bloggs@tus.ie"


def test_old_format():
    assert mk_email_address("Sam Bloggs", False) == "sbloggs@ait.ie"


def test_new_format_by_default():
    assert mk_email_address("Sam Bloggs") == "sam.bloggs@tus.ie"


def test_prepare_fullname():
    assert prepare_fullname("Sam Bloggs") == "Sam Bloggs"
    assert prepare_fullname("Sam Mac Bloggs") == "Sam Mac-Bloggs"
    assert prepare_fullname("Sam Mac Giolla Bloggs") == "Sam Mac-Giolla-Bloggs"


# ---------------------------------------------------------------- Question 2

def next_renewal(subscribed, today):
    """The next renewal on or after today, the days until it, and the years subscribed then."""
    renewal = subscribed.replace(year=today.year)
    if renewal < today:
        renewal = renewal.replace(year=today.year + 1)
    return renewal, (renewal - today).days, renewal.year - subscribed.year


def test_next_renewal():  # Fig 2-1, run on 11 May 2023
    today = datetime.date(2023, 5, 11)
    assert next_renewal(datetime.date(2012, 11, 10), today) == (datetime.date(2023, 11, 10), 183, 11)
    assert next_renewal(datetime.date(2005, 4, 30), today) == (datetime.date(2024, 4, 30), 355, 19)
    assert next_renewal(datetime.date(2020, 6, 1), today) == (datetime.date(2023, 6, 1), 21, 3)


def question2(shelve_name="subscriptions"):
    with shelve.open(shelve_name) as subscriptions:
        while True:
            choice = input("\n[A]dd [R]emove [D]isplay [C]lear [Q]uit: ").strip().lower()
            if choice == "a":
                name = input("Enter the service's name: ")
                if name in subscriptions:
                    print("The service already exists in the system")
                    continue
                date_string = input("Enter the original subscription date in the form dd/mm/YYYY: ")
                subscriptions[name] = datetime.datetime.strptime(date_string, "%d/%m/%Y").date()
                print("Added", name, "with Date", date_string)
            elif choice == "r":
                name = input("Enter the service's name: ")
                if name not in subscriptions:
                    print("The name does not exist in the system")
                    continue
                del subscriptions[name]
                print("Removed", name)
            elif choice == "d":
                if not subscriptions:
                    print("No subscriptions available")
                    continue
                today = datetime.date.today()
                print(f"{'Name':10}{'Next Renewal':>13}{'Days until renewal':>21}{'Years subscribed':>19}")
                for name in sorted(subscriptions):
                    renewal, days, years = next_renewal(subscriptions[name], today)
                    print(f"{name:10}{renewal.strftime('%d/%m/%Y'):>13}{days:>21}{years:>19}")
            elif choice == "c":
                subscriptions.clear()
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
        data_file = open(Path(data_folder) / "hosting_data.csv")
    except FileNotFoundError:
        print("Unable to open the file hosting_data.csv")
        return None
    os_frequencies = {}
    dns_list, connect_list, total_list = [], [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                company, os_name, dns, connect, total = line.strip().split(",")
            except ValueError:
                print("Line is not in a suitable format:", line.strip())
                continue
            os_frequencies[os_name] = os_frequencies.get(os_name, 0) + 1
            # The paper says the values convert cleanly, but the module's file has one that doesn't
            # (Aetna's Connect time is "#0.001"), so strip the stray character.
            dns_list.append(float(dns.lstrip("#")))
            connect_list.append(float(connect.lstrip("#")))
            total_list.append(float(total.lstrip("#")))

    fig, ax = plt.subplots(2, 2, figsize=(20, 20))
    fig.suptitle("Hosting Performance of Fortune 100 Websites")
    bins = [x / 10 for x in range(16)]
    ax[0, 0].hist(total_list, bins, edgecolor="black")
    ax[0, 0].set_title("Histogram of Total Times")
    ax[0, 0].set_xlabel("Total Time (seconds)")
    ax[0, 0].set_ylabel("Number of websites")
    ax[0, 1].boxplot(total_list, tick_labels=["Total Time"], showmeans=True, meanline=True)
    ax[0, 1].set_title("Box Plot of Total Times")
    ax[0, 1].set_ylabel("Time (seconds)")
    ax[1, 0].scatter(dns_list, connect_list, marker=".")
    ax[1, 0].set_title("Connect Time vs DNS Time")
    ax[1, 0].set_xlabel("DNS Lookup Time (seconds)")
    ax[1, 0].set_ylabel("Connect Time (seconds)")
    ax[1, 1].pie(os_frequencies.values(), labels=os_frequencies.keys(), autopct="%.0f%%")
    ax[1, 1].set_title("Operating Systems")
    fig.savefig(Path(data_folder) / "q3-hosting.png")
    return os_frequencies, len(total_list)


# ---------------------------------------------------------------- Question 4

USERNAME = r"[a-z][a-z0-9_-]*"


def is_username(value):
    return re.fullmatch(USERNAME, value) is not None


def test_usernames():  # Fig 4-1
    assert is_username("jbloggs")
    assert is_username("j-bloggs_123")
    assert not is_username("JBloggs")
    assert not is_username("3bloggs")
    assert not is_username("jblogg$")


def question4b(data_folder):
    exceeded = {}
    with open(Path(data_folder) / "exceeded_quota.log") as log:
        for line in log:
            result = re.search(rf"\b({USERNAME}) (\d+)\b", line)
            if result:
                exceeded[result.group(1)] = int(result.group(2))
    top = max(exceeded, key=exceeded.get)
    print("Username with highest amount exceeded:", top)
    return top, exceeded[top]


def question4c(data_folder):
    with open(Path(data_folder) / "exceeded_quota.log") as log:
        contents = log.read()
    faculties = re.findall(r"\d+ ([A-Za-z& ]*[A-Za-z])[ \t]*$", contents, re.MULTILINE)
    frequencies = {}
    for faculty in faculties:
        frequencies[faculty] = frequencies.get(faculty, 0) + 1
    top = max(frequencies, key=frequencies.get)
    print("Faculty with most users over the quota:", top)
    return top, frequencies[top]


if __name__ == "__main__":
    if "--subscriptions" in sys.argv:
        question2()
    else:
        folder = sys.argv[1] if len(sys.argv) > 1 else "."
        print(question3(folder))
        print(question4b(folder))
        print(question4c(folder))
