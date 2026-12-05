"""Worked answers: SCRP09001-29426 Applied Scripting, Repeat 2021/2022 (practical exam).

Moodle's data folder has no primary_schools.txt, and its air_pollution.csv has only
4 of the paper's 6 columns, so Q3 and Q4(b)/(c) are tested on small files built from
the paper's own excerpt and example line.
Unit tests:            python -m pytest 2021-22-repeat.py
Interactive parts:     python 2021-22-repeat.py --spheroid | --cipher
Documentation (1b):    python -m pydoc -w <module name>   (writes <module name>.html)
"""
import re
import sys
from math import log, pi, sqrt
from pathlib import Path
from string import ascii_lowercase

from pytest import approx


# ---------------------------------------------------------------- Question 1

def calc_ellipticity(a, c):
    """
    Calculate the ellipticity of an oblate spheroid

    Parameters
    ----------
    a : float
        The horizontal radius.
    c : float
        The vertical radius.

    Returns
    -------
    float
        The ellipticity.
    """
    return sqrt(1 - c ** 2 / a ** 2)


def calc_surface_area(a, c, e):
    """
    Calculate the surface area of an oblate spheroid

    Parameters
    ----------
    a : float
        The horizontal radius.
    c : float
        The vertical radius.
    e : float
        The ellipticity.

    Returns
    -------
    float
        The surface area.
    """
    return 2 * pi * a ** 2 + pi * c ** 2 / e * log((1 + e) / (1 - e))


def question1a():
    while True:
        a = float(input("Enter the horizontal radius: "))
        c = float(input("Enter the vertical radius: "))
        e = calc_ellipticity(a, c)
        print(f"The ellipticity is: {e:.3f}")
        print(f"The surface area is: {calc_surface_area(a, c, e):.3f}")
        if input("\nDo another calculation (y/n)? ").lower() != "y":
            break


# Part (c): in a separate file these start with
#   from pytest import approx
#   from q1_oblate_spheroid import calc_ellipticity, calc_surface_area
def test_calc_ellipticity():
    assert calc_ellipticity(6, 0.6) == approx(0.995, abs=0.0005)
    assert calc_ellipticity(3, 1) == approx(0.943, abs=0.0005)


def test_calc_surface_area():
    assert calc_surface_area(6, 0.6, calc_ellipticity(6, 0.6)) == approx(232.999, abs=0.0005)
    assert calc_surface_area(3, 1, calc_ellipticity(3, 1)) == approx(68.296, abs=0.0005)


# ---------------------------------------------------------------- Question 2

def make_cipher_alphabet(keyword):
    unique_letters = []
    for letter in keyword.lower():
        if letter in ascii_lowercase and letter not in unique_letters:
            unique_letters.append(letter)
    cipher_alphabet = {}
    for i in range(len(unique_letters)):
        cipher_alphabet[ascii_lowercase[i]] = unique_letters[i]
    remaining = [letter for letter in ascii_lowercase if letter not in unique_letters]
    for i in range(len(unique_letters), len(ascii_lowercase)):
        cipher_alphabet[ascii_lowercase[i]] = remaining[i - len(unique_letters)]
    return cipher_alphabet


def substitute(text, table):
    result = ""
    for character in text:
        lower = character.lower()
        result += table[lower] if lower in table else character
    return result


def encipher(message, cipher_alphabet):
    return substitute(message, cipher_alphabet)


def decipher(ciphertext, cipher_alphabet):
    return substitute(ciphertext, {cipher: plain for plain, cipher in cipher_alphabet.items()})


def question2():
    cipher_alphabet = make_cipher_alphabet(input("Enter the keyword: "))
    print(" ".join(cipher_alphabet.keys()))
    print(" ".join(cipher_alphabet.values()))
    choice = input("[E]ncipher or [D]ecipher? ").lower()
    if choice.startswith("e"):
        print("The ciphertext is:", encipher(input("Enter the message to encipher: "), cipher_alphabet))
    elif choice.startswith("d"):
        print("The plaintext message is:", decipher(input("Enter the ciphertext to decipher: "), cipher_alphabet))


def test_keyword_cipher():  # Figures 2-1, 2-3, 2-4 and 2-5
    cipher_alphabet = make_cipher_alphabet("zealously")
    assert "".join(cipher_alphabet.values()) == "zealousybcdfghijkmnpqrtvwx"
    message = "Our demands most moderate are: we only want the earth."
    ciphertext = "iqm logzhln ginp gilomzpo zmo: to ihfw tzhp pyo ozmpy."
    assert encipher(message, cipher_alphabet) == ciphertext
    assert decipher(ciphertext, cipher_alphabet) == message.lower()


# ---------------------------------------------------------------- Question 3

FIGURE_3_1 = """city,pm10,pm25,population,color_pm25,color_pm10
Andacollo,36.5466,17.82104027,9444,orange,darkred
Antofagasta,34.7365,9.15407,450979,green,darkred
Arica,23.22050177,11.3229,223600,yellow,yellow
Cerrillos,66.2702,31.2806,80832,darkorange,orange
Cerro Navia,61.7561,33.4068,132622,darkorange,orange
Chiguayante,30.2886,11.3906,85938,yellow,darkred
"""


def question3(data_file_path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    try:
        data_file = open(data_file_path)
    except FileNotFoundError:
        print("Unable to open the file", data_file_path)
        return None
    pm10_list, pm25_list, color_pm25_list, color_pm10_list = [], [], [], []
    with data_file:
        data_file.readline()
        for line in data_file:
            try:
                city, pm10, pm25, population, color_pm25, color_pm10 = line.strip().split(",")
            except ValueError:
                print("Line in invalid format:", line.strip())
                continue
            try:
                pm10, pm25 = float(pm10), float(pm25)
            except ValueError:
                print("Unable to convert a reading on line:", line.strip())
                continue
            pm10_list.append(pm10)
            pm25_list.append(pm25)
            color_pm25_list.append(color_pm25)
            color_pm10_list.append(color_pm10)

    pm10_counts = {colour: color_pm10_list.count(colour) for colour in sorted(set(color_pm10_list))}
    pm25_counts = {colour: color_pm25_list.count(colour) for colour in sorted(set(color_pm25_list))}
    fig, ax = plt.subplots(3, 1, figsize=(6, 18))
    ax[0].scatter(pm10_list, pm25_list, marker=".")
    ax[0].set_title("Scatter plot of pm25 vs pm10")
    ax[0].set_xlabel("pm10")
    ax[0].set_ylabel("pm25")
    # each segment is drawn in the colour it's named after
    ax[1].pie(pm10_counts.values(), labels=pm10_counts.keys(), colors=list(pm10_counts.keys()), autopct="%.0f%%")
    ax[1].set_title("Pie Chart of pm10 Color Ratings")
    ax[2].barh(list(pm25_counts.keys()), list(pm25_counts.values()))
    ax[2].set_title("Bar Chart of pm25 Color Ratings")
    ax[2].set_xlabel("Number of Cities")
    fig.savefig(Path(data_file_path).with_suffix(".png"))
    return pm10_counts, pm25_counts, len(pm10_list)


def test_question3(tmp_path):
    data = tmp_path / "air_pollution.csv"
    data.write_text(FIGURE_3_1 + "Broken line\nNowhere,n/a,1,1,red,red\n")
    pm10_counts, pm25_counts, count = question3(data)
    assert count == 6
    assert pm10_counts == {"darkred": 3, "orange": 2, "yellow": 1}
    assert pm25_counts == {"darkorange": 2, "green": 1, "orange": 1, "yellow": 2}
    assert question3(tmp_path / "missing.csv") is None


# ---------------------------------------------------------------- Question 4

ROLL_NUMBER = r"[012]\d{4}[A-Z]"


def is_roll_number(value):
    return re.fullmatch(ROLL_NUMBER, value) is not None


def test_roll_numbers():  # Figure 4-1
    assert is_roll_number("00359V")
    assert is_roll_number("11013N")
    assert not is_roll_number("68072G")
    assert not is_roll_number("N10843")
    assert not is_roll_number("1994L")
    assert not is_roll_number("199456B")


def largest_school(path):
    schools = {}
    with open(path) as data_file:
        for line in data_file:
            result = re.search(rf"\b({ROLL_NUMBER}) .* (\d+)$", line.strip())
            if result:
                schools[result.group(1)] = int(result.group(2))
    return max(schools, key=schools.get)


def busiest_authority(path):
    with open(path) as data_file:
        contents = data_file.read()
    frequencies = {}
    for authority in re.findall(rf"\b{ROLL_NUMBER} (.+) \d+$", contents, re.MULTILINE):
        frequencies[authority] = frequencies.get(authority, 0) + 1
    return max(frequencies, key=frequencies.get)


def test_schools(tmp_path):
    data = tmp_path / "primary_schools.txt"
    data.write_text(
        "S N COR NA FOLA 01607T Roscommon County Council 243\n"   # the paper's example line
        "SCOIL MHUIRE 00697S Cork County Council 612\n"
        "ST JOSEPHS N S 12345B Cork County Council 88\n"
    )
    assert largest_school(data) == "00697S"
    assert busiest_authority(data) == "Cork County Council"


if __name__ == "__main__":
    if "--spheroid" in sys.argv:
        question1a()
    elif "--cipher" in sys.argv:
        question2()
