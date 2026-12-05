# File input and exceptions · CodeRunner: Solution

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Solution / saved review   |                          |                     |

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[java]: https://the-moodler.github.io/assets/v/latest/file-icons/j/java-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[zip]: https://the-moodler.github.io/assets/v/latest/file-icons/z/zip-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png

[q-link]: <week-06-files-coderunner-paper.md>
[s-link]: <week-06-files-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928459>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

## Question 1

Some universities use a **Grade Point Average (GPA)** system to determine the level of degree awarded. A GPA is typically a decimal number between 0.0 and 4.0 (inclusive), where higher scores indicate stronger academic performance, as follows:

| GPA Range  | Degree Classification         |
|------------|-------------------------------|
| 3.7 - 4.00 | First Class Honours           |
| 3.0 - 3.69 | Second Class Honours, Grade 1 |
| 2.0 - 2.99 | Second Class Honours, Grade 2 |
| 1.0 - 1.99 | Third Class Honours / Pass    |
| Below 1.0  | Fail                          |

Write a program which inputs a GPA from the user and determines and displays the Degree Classification. Use exception handling to deal with the situation where the user has provided invalid input, in which case the program should inform the user that the input is invalid and prompt them again.

For example:

| Test                            | Input                        | Result                                                             |
|---------------------------------|------------------------------|--------------------------------------------------------------------|
| `# Max GPA`                     | `4.0`                        | `Enter your GPA (0.0-4.0): 4.0`                                    |
|                                 |                              | `First Class Honours`                                              |
| `# Max GPA`                     | `4`                          | `Enter your GPA (0.0-4.0): 4`                                      |
|                                 |                              | `First Class Honours`                                              |
| `# Mid-range First class`       | `3.85`                       | `Enter your GPA (0.0-4.0): 3.85`                                   |
|                                 |                              | `First Class Honours`                                              |
| `# Lower range first class`     | `3.7`                        | `Enter your GPA (0.0-4.0): 3.7`                                    |
|                                 |                              | `First Class Honours`                                              |
| `# High range 2.1`              | `3.69`                       | `Enter your GPA (0.0-4.0): 3.69`                                   |
|                                 |                              | `Second Class Honours, Grade 1`                                    |
| `# mid range 2.1`               | `3.33`                       | `Enter your GPA (0.0-4.0): 3.33`                                   |
|                                 |                              | `Second Class Honours, Grade 1`                                    |
| `# Low range 2.1`               | `3`                          | `Enter your GPA (0.0-4.0): 3`                                      |
|                                 |                              | `Second Class Honours, Grade 1`                                    |
| `# top end 2.2`                 | `2.99`                       | `Enter your GPA (0.0-4.0): 2.99`                                   |
|                                 |                              | `Second Class Honours, Grade 2`                                    |
| `# mid range 2.2`               | `2.67`                       | `Enter your GPA (0.0-4.0): 2.67`                                   |
|                                 |                              | `Second Class Honours, Grade 2`                                    |
| `# lower end 2.2`               | `2`                          | `Enter your GPA (0.0-4.0): 2`                                      |
|                                 |                              | `Second Class Honours, Grade 2`                                    |
| `# top end 3rd`                 | `1.99`                       | `Enter your GPA (0.0-4.0): 1.99`                                   |
|                                 |                              | `Third Class Honours / Pass`                                       |
| `# mid range 3rd`               | `1.45`                       | `Enter your GPA (0.0-4.0): 1.45`                                   |
|                                 |                              | `Third Class Honours / Pass`                                       |
| `# lower end 3rd`               | `1`                          | `Enter your GPA (0.0-4.0): 1`                                      |
|                                 |                              | `Third Class Honours / Pass`                                       |
| `# Fail`                        | `0.99`                       | `Enter your GPA (0.0-4.0): 0.99`                                   |
|                                 |                              | `Fail`                                                             |
| `# Mid range fail`              | `0.29`                       | `Enter your GPA (0.0-4.0): 0.29`                                   |
|                                 |                              | `Fail`                                                             |
| `# lower end fail`              | `0`                          | `Enter your GPA (0.0-4.0): 0`                                      |
|                                 |                              | `Fail`                                                             |
| `# Invalid too high`            | `4.01`                       | `Enter your GPA (0.0-4.0): 4.01`                                   |
|                                 | `3.99`                       | `Invalid GPA: must be between 0.0 and 4.0. Try again.`             |
|                                 |                              | `Enter your GPA (0.0-4.0): 3.99`                                   |
|                                 |                              | `First Class Honours`                                              |
| `# Invalid too low`             | `-0.1`                       | `Enter your GPA (0.0-4.0): -0.1`                                   |
|                                 | `0.1`                        | `Invalid GPA: must be between 0.0 and 4.0. Try again.`             |
|                                 |                              | `Enter your GPA (0.0-4.0): 0.1`                                    |
|                                 |                              | `Fail`                                                             |
| `# Invalid - non-numeric input` | `100%`                       | `Enter your GPA (0.0-4.0): 100%`                                   |
|                                 | `Four`                       | `Invalid input: please enter a number between 0 and 4. Try again.` |
|                                 | `4`                          | `Enter your GPA (0.0-4.0): Four`                                   |
|                                 | `4`                          | `Invalid input: please enter a number between 0 and 4. Try again.` |
|                                 |                              | `Enter your GPA (0.0-4.0): 4`                                      |
|                                 |                              | `First Class Honours`                                              |
| `# Invalid - non-numeric input` | `What's a GPA`               | `Enter your GPA (0.0-4.0): What's a GPA`                           |
|                                 | `I don't know what to enter` | `Invalid input: please enter a number between 0 and 4. Try again.` |
|                                 | `3.5`                        | `Enter your GPA (0.0-4.0): I don't know what to enter`             |
|                                 |                              | `Invalid input: please enter a number between 0 and 4. Try again.` |
|                                 |                              | `Enter your GPA (0.0-4.0): 3.5`                                    |
|                                 |                              | `Second Class Honours, Grade 1`                                    |

Answer:(penalty regime: 10, 20, ... %)

---

## Answer 1

```py
"""Grade Point Average Award"""
import math
from typing import NamedTuple

MIN_GPA = 0.0
MAX_GPA = 4.0


class Award(NamedTuple):
    """A degree classification with its GPA range (min inclusive, max exclusive)."""

    label: str
    min_gpa: float
    max_gpa: float

    def matches(self, gpa: float) -> bool:
        """Return True if the GPA falls within this award's range."""
        return self.min_gpa <= gpa < self.max_gpa


AWARDS = [
    Award("First Class Honours", 3.7, math.inf),
    Award("Second Class Honours, Grade 1", 3.0, 3.7),
    Award("Second Class Honours, Grade 2", 2.0, 3.0),
    Award("Third Class Honours / Pass", 1.0, 2.0),
    Award("Fail", MIN_GPA, 1.0),
]


def get_gpa() -> float:
    """Prompt until a valid GPA is entered and return it."""
    while True:
        try:
            gpa = float(input(f"Enter your GPA ({MIN_GPA}\u2013{MAX_GPA}): "))
        except ValueError:
            print(
                f"Invalid input: please enter a number between "
                f"{int(MIN_GPA)} and {int(MAX_GPA)}. Try again."
            )
            continue
        if MIN_GPA <= gpa <= MAX_GPA:
            return gpa
        print(f"Invalid GPA: must be between {MIN_GPA} and {MAX_GPA}. Try again.")


def classify(gpa: float) -> str:
    """Return the label of the award matching the GPA."""
    for award in AWARDS:
        if award.matches(gpa):
            return award.label
    raise ValueError(f"No award matches GPA {gpa}")


def main() -> None:
    """Main method docstring comment."""
    gpa = get_gpa()
    print(classify(gpa))


if __name__ == "__main__":
    main()
```

---

## Question 2

In India, Elections were held throughout 2022 to elect the retiring members of the Rajya Sabha, the Indian Parliament's upper house.

The file `rajya_sabha_elections.csv` contains data on the Elections. An excerpt of the file is:

| State          | Members retiring | Date of retirement |
|----------------|-----------------:|-------------------:|
| Andhra Pradesh |                4 |       21 June 2022 |
| Assam          |                2 |       2 April 2022 |
| Bihar          |                5 |        7 July 2022 |
| Chhattisgarh   |                2 |       29 June 2022 |
| Haryana        |                2 |      1 August 2022 |

The first line contains the column headings. The columns are:  
**State** - The name of the State  
**Members Retiring** - The number of Members Retiring from the State in 2022 (and so the number of seats available)  
**Date of retirement** - The date the Members are retiring

Write and test a program to calculate the mean number of Members Retiring per State, as follows:

- Input the filename
- Try to open the specified file for reading; if it fails, display a message then exit
- Initialise an empty list for the number of members retiring
- Read in the first line containing the headers
- For each line in the file
  - Try to split the line into 3 variables; if it fails, display a message and continue to next line
  - Try to add the number of members retiring to the list, converting as appropriate; if it fails, display a message and continue to next line
- Determine and display
  - The mean number of Members Retiring per State, to 1 decimal place (ignoring States/Districts that have no Electors value)

Include Exception Handling wherever appropriate.

For example:

| Test                                           | Input                              | Result                                                   |
|------------------------------------------------|------------------------------------|----------------------------------------------------------|
| `# Correct Answers, no exceptions encountered` | `rajya_sabha_elections.csv`        | `Enter the filename: rajya_sabha_elections.csv`          |
|                                                |                                    | `Mean Members Retiring per State: 3.3`                   |
| `# FileNotFound exception`                     | `india_no_file.csv`                | `Enter the filename: india_no_file.csv`                  |
|                                                |                                    | `Unable to open the file india_no_file.csv`              |
| `# Data File containing errors`                | `rajya_sabha_elections_errors.csv` | `Enter the filename: rajya_sabha_elections_errors.csv`   |
|                                                |                                    | `Line has invalid format: Jammu and Kashmir,`            |
|                                                |                                    | `Invalid or missing number of members for Nagaland`      |
|                                                |                                    | `Invalid or missing number of members for Uttar Pradesh` |
|                                                |                                    | `Mean Members Retiring per State: 3.1`                   |

Answer:(penalty regime: 10, 20, ... %)

---

## Answer 2

```py
from typing import TextIO


def parse_members_file(file: TextIO) -> list[int]:
    """Read the file and return a list of members retiring per state."""
    field_separator = ","
    members_list = []
    file.readline()
    for line in file:
        line = line.strip()
        try:
            state, members, _ = line.split(field_separator)
        except ValueError:
            print(f"Line has invalid format: {line}")
            continue
        try:
            members_list.append(int(members))
        except ValueError:
            print(f"Invalid or missing number of members for {state}")
    return members_list


def main() -> None:
    """Main method docstring comment."""
    filename = input("Enter the filename: ")
    try:
        with open(filename, "r") as file:
            members_list = parse_members_file(file)
    except OSError:
        print(f"Unable to open the file {filename}")
        return
    if not members_list:
        print("No data for calculation")
        return
    mean = sum(members_list) / len(members_list)
    print(f"Mean Members Retiring per State: {mean:.1f}")


if __name__ == "__main__":
    main()
```

---

## Question 3

The file `uk_european_2019.csv` is a comma-separated values file containing information from the 2019 UK European Parliament Elections:

| Constituency       |   Turnout | Percent | Seats |
|--------------------|----------:|--------:|------:|
| East Midlands      | 1,183,227 |   34.90 |     5 |
| East of England    | 1,603,017 |   36.37 |     7 |
| London             | 2,241,681 |   41.30 |     8 |
| North East England |   619,854 |   32.70 |     3 |
| North West England | 1,744,858 |   33.11 |     8 |

The first line contains the column headings. The columns are:  
**Constituency** - The name of the Constituency  
**Turnout** - The total number of votes cast in this Constituency  
**Percent** - The percentage turnout, based on the number of eligible voters  
**Seats** - The number of MEPs returned by this Constituency

Write and test a program to calculate the average percentage turnout per constituency, as follows:

- Input the filename
- Try to open the specified file for reading; if it fails, display a message then exit
- Initialise empty lists for the turnout
- Read in the first line containing the headers
- For each line in the file
  - Try to split the line into 4 variables; if it fails, display a message and continue to next line
  - Try to add the percentage turnout to the list, converting as appropriate; if it fails, display a message and continue to next line
- Determine and display the average percentage turnout, to the nearest integer (ignoring constituencies that have no percentage turnout value)

Include Exception Handling wherever appropriate.

For example:

| Test                                           | Input                          | Result                                                               |
|------------------------------------------------|--------------------------------|----------------------------------------------------------------------|
| `# Correct Answers, no exceptions encountered` | `uk_european_2019.csv`         | `Enter the filename: uk_european_2019.csv`                           |
|                                                |                                | `Average Turnout: 37%`                                               |
| `# FileNotFound exception`                     | `uk_european_2019_no_file.csv` | `Enter the filename: uk_european_2019_no_file.csv`                   |
|                                                |                                | `Unable to open the specified file: uk_european_2019_no_file.csv`    |
| `# Data File containing errors`                | `uk_european_2019_errors.csv`  | `Enter the filename: uk_european_2019_errors.csv`                    |
|                                                |                                | `Line has invalid format: Gibraltar`                                 |
|                                                |                                | `Invalid or missing Percentage Turnout for London`                   |
|                                                |                                | `Invalid or missing Percentage Turnout for Northern Ireland`         |
|                                                |                                | `Invalid or missing Percentage Turnout for Wales`                    |
|                                                |                                | `Average Turnout: 36%`                                               |
| `# Data File with all data missing`            | `uk_european_2019_no_data.csv` | `Enter the filename: uk_european_2019_no_data.csv`                   |
|                                                |                                | `Invalid or missing Percentage Turnout for East Midlands`            |
|                                                |                                | `Invalid or missing Percentage Turnout for East of England`          |
|                                                |                                | `Invalid or missing Percentage Turnout for London`                   |
|                                                |                                | `Invalid or missing Percentage Turnout for North East England`       |
|                                                |                                | `Invalid or missing Percentage Turnout for North West England`       |
|                                                |                                | `Invalid or missing Percentage Turnout for Northern Ireland`         |
|                                                |                                | `Invalid or missing Percentage Turnout for Scotland`                 |
|                                                |                                | `Invalid or missing Percentage Turnout for South East England`       |
|                                                |                                | `Invalid or missing Percentage Turnout for South West England`       |
|                                                |                                | `Invalid or missing Percentage Turnout for Wales`                    |
|                                                |                                | `Invalid or missing Percentage Turnout for West Midlands`            |
|                                                |                                | `Invalid or missing Percentage Turnout for Yorkshire and the Humber` |
|                                                |                                | `No data for calculation`                                            |

Answer:(penalty regime: 10, 20, ... %)

---

## Answer 3

```py
"""Determine and display the average percentage turnout"""

from typing import TextIO


def parse_turnout_file(file: TextIO) -> list[float]:
    """Read the file and return a list of percentage turnouts."""
    field_separator = ","
    turnout_list = []
    file.readline()
    for line in file:
        line = line.strip()
        try:
            constituency, _, percent, _ = line.split(field_separator)
        except ValueError:
            print(f"Line has invalid format: {line}")
            continue
        try:
            turnout_list.append(float(percent))
        except ValueError:
            print(f"Invalid or missing Percentage Turnout for {constituency}")
    return turnout_list


def main() -> None:
    """Main method docstring comment."""
    filename = input("Enter the filename: ")
    try:
        with open(filename, "r") as file:
            turnout_list = parse_turnout_file(file)
    except OSError:
        print(f"Unable to open the specified file: {filename}")
        return
    if not turnout_list:
        print("No data for calculation")
        return
    average = sum(turnout_list) / len(turnout_list)
    print(f"Average Turnout: {average:.0f}%")


if __name__ == "__main__":
    main()
```

---

## Question 4

The file `Camogie_2024.csv` (available on [Moodle here](https://moodle.midlands.tus.ie/mod/folder/view.php?id=928460)) contains data on the counties that have competed in the All-Ireland Camogie final, up to 2024, in alphabetical order. The following is an excerpt:

| Team   | Wins | Last final won | Runners-up | Last final lost | Total final appearances |
|--------|-----:|---------------:|-----------:|----------------:|------------------------:|
| Antrim |    6 |           1979 |         10 |            1973 |                      16 |
| Cork   |   30 |           2024 |         22 |            2022 |                      52 |
| Derry  |    0 |              - |          1 |            1954 |                       1 |
| Down   |    0 |              - |          1 |            1948 |                       1 |
| Dublin |   26 |           1984 |         10 |            1986 |                      36 |
| Galway |    4 |           2021 |         17 |            2024 |                      21 |

Other files provide information on Men's Gaelic Football and Ladies Gaelic Football. The first line of each file contains the column headings. The columns are:

**Team** - The name of the county  
**Wins** - The number of times that county won the All-Ireland final  
**Last final won** - The year of the county’s most recent win (- means they never won it)  
**Runners-up** - The number of finals they lost  
**Last final lost** - The year of the county’s most recent final loss (- means they never lost)  
**Total final appearances** - The number of finals they appeared in  

Write and test a program that inputs the filename and then, after reading the headers line, reads in the data into lists (where required modifying/converting data into numbers before adding to each list) and then determines and displays the following information:

1. The number of counties that have competed in an All-Ireland Final (length of teams_list)
2. The total number of All-Ireland finals (sum of the wins_list)
3. The average number of wins per county (2 divided by 1), correct to 1 decimal place.
4. The current champions:

    - Find the latest year (the maximum of the last_win_list)
    - Find the index of the latest year in the last_win_list
    - Display the value at the corresponding index of the teams_list

5. The county with the most wins, their number of wins and their most recent win

    - Find the maximum value in the wins_list
    - Find the index of the maximum in the wins_list
    - Display the value at the corresponding index of the teams_list the maximum wins values and the corresponding index of the last_final_won_list

6. The county with the highest winning percentage, their win percentage and their most recent win

    - Create a list representing each counties win percentage (100 * wins / appearances)
    - Find the maximum value in the win_percentage_list
    - Display the value at the corresponding index of the teams_list the maximum wins values and the corresponding index of the last_final_won_list

**Important**  

Only use the features that have been included in the course up to this point. (No dictionaries). No need to deal with exceptions for this exercise.

Note: [Instructions for a similar exercise](https://moodle.midlands.tus.ie/mod/resource/view.php?id=662061) may provide hints on how to approach this exercise.

For example:

| Test                        | Input                   | Result                                                         |
|-----------------------------|-------------------------|----------------------------------------------------------------|
| `# 2023 Camogie Data`       | `Camogie_2023.csv`      | `Enter the filename: Camogie_2023.csv`                         |
|                             |                         | `Number of Counties: 13`                                       |
|                             |                         | `Total number of All-Ireland finals: 92`                       |
|                             |                         | `Average number of wins per county: 7.1`                       |
|                             |                         | `Current champions (winners in 2023): Cork`                    |
|                             |                         | `Most wins: Cork with 29 wins, most recently in 2023`          |
|                             |                         | `Highest Win Ratio: Dublin with 72%, most recently in 1984`    |
| `# 2024 Camogie Data`       | `Camogie_2024.csv`      | `Enter the filename: Camogie_2024.csv`                         |
|                             |                         | `Number of Counties: 13`                                       |
|                             |                         | `Total number of All-Ireland finals: 93`                       |
|                             |                         | `Average number of wins per county: 7.2`                       |
|                             |                         | `Current champions (winners in 2024): Cork`                    |
|                             |                         | `Most wins: Cork with 30 wins, most recently in 2024`          |
|                             |                         | `Highest Win Ratio: Dublin with 72%, most recently in 1984`    |
| `# 2025 Camogie Data`       | `Camogie_2025.csv`      | `Enter the filename: Camogie_2025.csv`                         |
|                             |                         | `Number of Counties: 13`                                       |
|                             |                         | `Total number of All-Ireland finals: 94`                       |
|                             |                         | `Average number of wins per county: 7.2`                       |
|                             |                         | `Current champions (winners in 2025): Galway`                  |
|                             |                         | `Most wins: Cork with 30 wins, most recently in 2024`          |
|                             |                         | `Highest Win Ratio: Dublin with 72%, most recently in 1984`    |
| `# 2023 Ladies Gaelic Data` | `LadiesGaelic_2023.csv` | `Enter the filename: LadiesGaelic_2023.csv`                    |
|                             |                         | `Number of Counties: 18`                                       |
|                             |                         | `Total number of All-Ireland finals: 50`                       |
|                             |                         | `Average number of wins per county: 2.8`                       |
|                             |                         | `Current champions (winners in 2023): Dublin`                  |
|                             |                         | `Most wins: Cork with 11 wins, most recently in 2016`          |
|                             |                         | `Highest Win Ratio: Meath with 100%, most recently in 2022`    |
| `# 2024 Ladies Gaelic Data` | `LadiesGaelic_2024.csv` | `Enter the filename: LadiesGaelic_2024.csv`                    |
|                             |                         | `Number of Counties: 18`                                       |
|                             |                         | `Total number of All-Ireland finals: 51`                       |
|                             |                         | `Average number of wins per county: 2.8`                       |
|                             |                         | `Current champions (winners in 2024): Kerry`                   |
|                             |                         | `Most wins: Kerry with 12 wins, most recently in 2024`         |
|                             |                         | `Highest Win Ratio: Meath with 100%, most recently in 2022`    |
| `# 2025 Ladies Gaelic Data` | `LadiesGaelic_2025.csv` | `Enter the filename: LadiesGaelic_2025.csv`                    |
|                             |                         | `Number of Counties: 18`                                       |
|                             |                         | `Total number of All-Ireland finals: 52`                       |
|                             |                         | `Average number of wins per county: 2.9`                       |
|                             |                         | `Current champions (winners in 2025): Dublin`                  |
|                             |                         | `Most wins: Kerry with 12 wins, most recently in 2024`         |
|                             |                         | `Highest Win Ratio: Cork with 84%, most recently in 2016`      |
| `# 2023 Men's Gaelic Data`  | `MensGaelic_2023.csv`   | `Enter the filename: MensGaelic_2023.csv`                      |
|                             |                         | `Number of Counties: 25`                                       |
|                             |                         | `Total number of All-Ireland finals: 136`                      |
|                             |                         | `Average number of wins per county: 5.4`                       |
|                             |                         | `Current champions (winners in 2023): Dublin`                  |
|                             |                         | `Most wins: Kerry with 38 wins, most recently in 2022`         |
|                             |                         | `Highest Win Ratio: Limerick with 100%, most recently in 1896` |
| `# 2024 Men's Gaelic Data`  | `MensGaelic_2024.csv`   | `Enter the filename: MensGaelic_2024.csv`                      |
|                             |                         | `Number of Counties: 25`                                       |
|                             |                         | `Total number of All-Ireland finals: 137`                      |
|                             |                         | `Average number of wins per county: 5.5`                       |
|                             |                         | `Current champions (winners in 2024): Armagh`                  |
|                             |                         | `Most wins: Kerry with 38 wins, most recently in 2022`         |
|                             |                         | `Highest Win Ratio: Limerick with 100%, most recently in 1896` |
| `# 2025 Men's Gaelic Data`  | `MensGaelic_2025.csv`   | `Enter the filename: MensGaelic_2025.csv`                      |
|                             |                         | `Number of Counties: 25`                                       |
|                             |                         | `Total number of All-Ireland finals: 138`                      |
|                             |                         | `Average number of wins per county: 5.5`                       |
|                             |                         | `Current champions (winners in 2025): Kerry`                   |
|                             |                         | `Most wins: Kerry with 39 wins, most recently in 2025`         |
|                             |                         | `Highest Win Ratio: Limerick with 100%, most recently in 1896` |

Answer:(penalty regime: 10, 20, ... %)

---

## Answer 4

```py
"""Team Stats"""

from typing import NamedTuple, TextIO

NO_YEAR_MARKER = "-"
NO_YEAR_VALUE = 0


class Team(NamedTuple):
    """A county's All-Ireland final record."""

    name: str
    wins: int
    last_win: int
    appearances: int

    @property
    def win_percentage(self) -> float:
        """Return the percentage of appearances that were wins."""
        return 100 * self.wins / self.appearances


def parse_teams_file(file: TextIO) -> list[Team]:
    """Read the file and return a list of Team records."""

    field_separator = ","

    teams = []
    file.readline()
    for line in file:
        name, wins, last_won, runners_up, last_lost, appearances = line.strip().split(
            field_separator
        )
        last_win = NO_YEAR_VALUE if last_won == NO_YEAR_MARKER else int(last_won)
        teams.append(Team(name, int(wins), last_win, int(appearances)))
    return teams


def display_summary(teams: list[Team]) -> None:
    """Display the number of counties, total finals and average wins per county."""

    number_of_counties = len(teams)
    total_finals = sum(team.wins for team in teams)
    average_wins = total_finals / number_of_counties

    print(f"Number of Counties: {number_of_counties}")
    print(f"Total number of All-Ireland finals: {total_finals}")
    print(f"Average number of wins per county: {average_wins:.1f}")


def display_champions(teams: list[Team]) -> None:
    """Display the current champions."""

    champion = max(teams, key=lambda team: team.last_win)
    print(f"Current champions (winners in {champion.last_win}): {champion.name}")


def display_most_wins(teams: list[Team]) -> None:
    """Display the county with the most wins."""

    best = max(teams, key=lambda team: team.wins)
    print(
        f"Most wins: {best.name} with {best.wins} wins, "
        f"most recently in {best.last_win}"
    )


def display_best_win_ratio(teams: list[Team]) -> None:
    """Display the county with the highest winning percentage."""

    best = max(teams, key=lambda team: team.win_percentage)
    print(
        f"Highest Win Ratio: {best.name} with {int(best.win_percentage)}%, "
        f"most recently in {best.last_win}"
    )


def main() -> None:
    """Main method docstring comment."""

    filename = input("Enter the filename: ")
    with open(filename, "r") as file:
        teams = parse_teams_file(file)

    display_summary(teams)
    display_champions(teams)
    display_most_wins(teams)
    display_best_win_ratio(teams)


if __name__ == "__main__":
    main()
```

```py
from typing import TextIO

NO_YEAR_MARKER = "-"
NO_YEAR_VALUE = 0


def parse_finals_file(
    file: TextIO,
) -> tuple[list[str], list[int], list[int], list[int]]:
    """Read the file and return the teams, wins, last won and appearances lists."""

    field_separator = ","

    team_column_index = 0
    wins_column_index = 1
    last_won_column_index = 2
    appearances_column_index = 5

    teams_list = []
    wins_list = []
    last_win_list = []
    appearances_list = []

    file.readline()

    for line in file:

        fields = line.strip().split(field_separator)
        teams_list.append(fields[team_column_index])
        wins_list.append(int(fields[wins_column_index]))
        last_won = fields[last_won_column_index]

        if last_won == NO_YEAR_MARKER:
            last_win_list.append(NO_YEAR_VALUE)
        else:
            last_win_list.append(int(last_won))
        appearances_list.append(int(fields[appearances_column_index]))

    return teams_list, wins_list, last_win_list, appearances_list


def main() -> None:
    """Main method docstring comment."""

    filename = input("Enter the filename: ")
    with open(filename, "r") as file:
        teams_list, wins_list, last_win_list, appearances_list = parse_finals_file(file)

    number_of_counties = len(teams_list)
    total_finals = sum(wins_list)
    average_wins = total_finals / number_of_counties

    latest_year = max(last_win_list)
    latest_index = last_win_list.index(latest_year)

    most_wins = max(wins_list)
    most_wins_index = wins_list.index(most_wins)

    win_percentage_list = []
    for index in range(number_of_counties):
        win_percentage_list.append(100 * wins_list[index] / appearances_list[index])
    best_percentage = max(win_percentage_list)
    best_index = win_percentage_list.index(best_percentage)

    print(f"Number of Counties: {number_of_counties}")
    print(f"Total number of All-Ireland finals: {total_finals}")
    print(f"Average number of wins per county: {average_wins:.1f}")
    print(f"Current champions (winners in {latest_year}): {teams_list[latest_index]}")
    print(
        f"Most wins: {teams_list[most_wins_index]} with {most_wins} wins, "
        f"most recently in {last_win_list[most_wins_index]}"
    )
    print(
        f"Highest Win Ratio: {teams_list[best_index]} with {int(best_percentage)}%, "
        f"most recently in {last_win_list[best_index]}"
    )


if __name__ == "__main__":
    main()
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
