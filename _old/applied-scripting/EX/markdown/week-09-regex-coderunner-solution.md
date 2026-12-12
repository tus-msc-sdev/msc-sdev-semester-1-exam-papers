# Regular expressions · CodeRunner: Solution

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

[q-link]: <week-09-regex-coderunner-paper.md>
[s-link]: <week-09-regex-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928516>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

The format of the Personal Public Service Number (PPS Number) has changed since it was introduced in the 1970's:

1. Up to 2012 the main format was a 7-digit number followed by a single letter e.g. 1234567A

2. From 2013 onward, the format is a 7-digit number followed by two letters, e.g. 1234567AB.

3. Prior to the introduction of PPSNs in 1979, the Social Welfare Insurance Number (SWIN) was used which had the format 123456 or 123456A, that is a 6-digit number, optionally followed by a letter.

Write a program which inputs a string representing a PPSN/SWIN and uses Python's `re` (regular expression) module to determine and display which format it is (SWIN, old PPSN or new PPSN), or if it is not valid.

(The above is a simplification for the purposes of the Exercise. For more information see <https://en.wikipedia.org/wiki/Personal_Public_Service_Number>

For example:

| Input       | Result                           |
|-------------|----------------------------------|
| `1234567FA` | `Enter the PPSN/SWIN: 1234567FA` |
|             | `Valid PPSN 2013-present`        |
| `1087620DH` | `Enter the PPSN/SWIN: 1087620DH` |
|             | `Valid PPSN 2013-present`        |
| `HA8023123` | `Enter the PPSN/SWIN: HA8023123` |
|             | `Not a valid PPSN or SWIN`       |
| `4567432L`  | `Enter the PPSN/SWIN: 4567432L`  |
|             | `Valid PPSN up to 2012`          |
| `912345`    | `Enter the PPSN/SWIN: 912345`    |
|             | `Valid SWIN pre-1979`            |
| `912345D`   | `Enter the PPSN/SWIN: 912345D`   |
|             | `Valid SWIN pre-1979`            |
| `12345`     | `Enter the PPSN/SWIN: 12345`     |
|             | `Not a valid PPSN or SWIN`       |
| `12345A`    | `Enter the PPSN/SWIN: 12345A`    |
|             | `Not a valid PPSN or SWIN`       |
| `312345RN`  | `Enter the PPSN/SWIN: 312345RN`  |
|             | `Not a valid PPSN or SWIN`       |

Starting code:

```python
import re
```

---

### Answer 1

```py
"""
Answer 1
Checks a PPSN or SWIN and output which format it is.
"""

import re


def get_ppsn_message(ppsn: str) -> str:
    """Return a validation message for the given PPSN or SWIN string."""
    is_valid_pre_2012_ppsn = re.fullmatch(r"\d{7}[A-Za-z]", ppsn)
    is_valid_post_2013_ppsn = re.fullmatch(r"\d{7}[A-Za-z]{2}", ppsn)
    is_valid_swin = re.fullmatch(r"\d{6}[A-Za-z]?", ppsn)

    if is_valid_post_2013_ppsn:
        return "Valid PPSN 2013-present"
    if is_valid_pre_2012_ppsn:
        return "Valid PPSN up to 2012"
    if is_valid_swin:
        return "Valid SWIN pre-1979"
    return "Not a valid PPSN or SWIN"


def main() -> None:
    """Main function."""
    ppsn = input("Enter the PPSN/SWIN: ")
    print(get_ppsn_message(ppsn))


if __name__ == "__main__":
    main()
```

### Question 2

The file **employees.txt**  (available here <https://moodle.midlands.tus.ie/mod/folder/view.php?id=852147>) contains information on employees in a company.

Each line contains the following:  
**Name PPS Number Salary Department**  
for example  
**Professor Jonathan Frink 7793093AX 660000 Research**

Write a program which determines the employee with the highest salary and displays their PPS Number, as follows:

- Create an empty dictionary to store the PPS Numbers and salaries
- Open the file
- For each line of the file Use a single regular expression to find the PPS Number and the salary, and capture both of these values separately. Insert the PPS Number and the salary into the dictionary.
- Determine and display the PPS Number with the highest salary.

For example:

| Result                                                |
|-------------------------------------------------------|
| `PPSN of employee with the highest salary: 8787142RB` |

---

### Answer 2

```py
"""
Answer 2
Reads employees.txt and shows the PPSN with the highest salary.
"""

import re

PPSN_SALARY_PATTERN = r"(\d{7}[A-Za-z]{1,2})\s+(\d+)"


def read_file(filename: str) -> list[str]:
    """Read and return lines from the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.readlines()


def process_line(line: str, pattern: re.Pattern) -> tuple[str, int] | None:
    """Extract PPSN and salary from a line; return None if no match."""
    match = re.search(pattern, line)
    if match:
        return match.group(1), int(match.group(2))
    return None


def calculate_salaries(filename: str) -> dict[str, int]:
    """Return a dictionary of PPSN to salary from the given file."""
    salaries: dict[str, int] = {}
    pattern = re.compile(PPSN_SALARY_PATTERN)
    for line in read_file(filename):
        result = process_line(line, pattern)
        if result:
            ppsn, salary = result
            salaries[ppsn] = salary
    return salaries


def main() -> None:
    """Main function."""
    filename = "employees.txt"
    salaries = calculate_salaries(filename)
    top_ppsn = max(salaries, key=salaries.get)
    print(f"PPSN of employee with the highest salary: {top_ppsn}")


if __name__ == "__main__":
    main()
```

### Question 3

Write a program which determines and displays the Department with the highest number of employees in the **employees.txt** file, as follows:

- Create an empty dictionary to store the Departments and their frequencies
- Open the file
- Read in the entire contents of the file as a string
- Use a regular expression to find every Department and capture it; this returns a list of the Departments.
- For each Department in the list
  - If the Department is not in the dictionary, then insert it with a frequency of 1
  - Otherwise increase the Department’s frequency by 1
- Display the Department associated with the highest frequency

For example:

| Result                                       |
|----------------------------------------------|
| `Department with most employees: Management` |

---

### Answer 3

```py
"""
Answer 3
Reads employees.txt and shows the department with the most employees.
"""

import re

DEPARTMENT_PATTERN = r"\d{7}[A-Za-z]{1,2}\s+\d+\s+(\w+)"


def read_file(filename: str) -> str:
    """Read and return the full contents of the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.read()


def get_departments(contents: str) -> dict[str, int]:
    """Return a dictionary of department names and their employee counts."""
    departments: dict[str, int] = {}
    pattern = re.compile(DEPARTMENT_PATTERN)
    for dept in re.findall(pattern, contents):
        departments[dept] = departments.get(dept, 0) + 1
    return departments


def main() -> None:
    """Main function."""
    filename = "employees.txt"
    contents = read_file(filename)
    departments = get_departments(contents)
    top_dept = max(departments, key=departments.get)
    print(f"Department with most employees: {top_dept}")


if __name__ == "__main__":
    main()
```

### Question 4

A webserver's **access**log file contains records of requests to a web server:

```log
207.46.13.173 - - [20/Dec/2020:06:12:11 +0100] "GET /HTTP/1.1" 200 10479 "-" "Mozilla/5.0"
```

It includes the response status codes, e.g. 200 (successful request). This appears after the protocol, which is either HTTP/1.0 or HTTP/1.1 There's also a double-quotation mark **"** after the protocol.

A series of files have been generated representing the logs for three days. The files are available here: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=852147>

Write a program which uses a regular expression to determine and display the frequency of each response status code in an access log file.

One approach is as follows:

- Input the filename
- Open the file
- Create a dictionary **status_codes_dict** to store each status code and its frequency
- Compile a regular expression to match the protocol HTTP/1.0 or HTTP/1.1 followed by double-quotes, a space and the 3-digit response status code, and capture the status code.
- For each line in the file
  - Use `re.search()` to apply the regex to the current line
  - If there’s a match Store the status code from the match object Insert the status code in the dictionary, or increase its frequency, as appropriate
- Display each status code and the corresponding frequency

Sort the dictionary in order by its keys (the status codes) and use an f-string:

```py
for code in sorted(status_codes_dict):
    print(f"{str(code):6} {status_codes_dict[code]:>6}")
```

For example:

| Test           | Input                   | Result                                      |
|----------------|-------------------------|---------------------------------------------|
| `# 2023-10-31` | `access_2023_10_31.log` | `Enter the filename: access_2023_10_31.log` |
|                |                         | `Code Frequency`                            |
|                |                         | `200       661`                             |
|                |                         | `304         1`                             |
|                |                         | `400        35`                             |
|                |                         | `401       154`                             |
|                |                         | `403        42`                             |
|                |                         | `404     58149`                             |
|                |                         | `405         1`                             |
|                |                         | `406         1`                             |
|                |                         | `417         1`                             |
|                |                         | `500         1`                             |
|                |                         | `501         2`                             |
| `# 2023-11-02` | `access_2023_11_02.log` | `Enter the filename: access_2023_11_02.log` |
|                |                         | `Code Frequency`                            |
|                |                         | `200       516`                             |
|                |                         | `404        51`                             |
| `# 2023-11-03` | `access_2023_11_03.log` | `Enter the filename: access_2023_11_03.log` |
|                |                         | `Code Frequency`                            |
|                |                         | `200       254`                             |
|                |                         | `206       407`                             |
|                |                         | `404        50`                             |
|                |                         | `501         1`                             |

---

### Answer 4

```py
"""
Answer 4
Reads an access log and shows how many times each status code appears.
"""

import re

STATUS_CODE_PATTERN = r'HTTP/1\.[01]" (\d{3})'


def read_file(filename: str) -> list[str]:
    """Read and return lines from the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.readlines()


def count_status_code(
    line: str, pattern: re.Pattern, status_codes: dict[str, int]
) -> None:
    """Match a status code in the line and update the frequency dictionary."""
    match = re.search(pattern, line)
    if match:
        code = match.group(1)
        status_codes[code] = status_codes.get(code, 0) + 1


def get_status_codes(filename: str) -> dict[str, int]:
    """Return a dictionary of status codes with frequencies from the file."""
    status_codes: dict[str, int] = {}
    pattern = re.compile(STATUS_CODE_PATTERN)
    for line in read_file(filename):
        count_status_code(line, pattern, status_codes)
    return status_codes


def print_frequencies(status_codes: dict[str, int]) -> None:
    """Print each status code and its frequency, sorted by code."""
    print("Code Frequency")
    for code in sorted(status_codes):
        print(f"{str(code):6} {status_codes[code]:>6}")


def main() -> None:
    """Main function."""
    filename = input("Enter the filename: ")
    status_codes = get_status_codes(filename)
    print_frequencies(status_codes)


if __name__ == "__main__":
    main()
```

### Question 5

The Guardian newspaper tracks the Top Scorers in the English Premier league each season. The information is provided in a series of text files which have the format:  

*number of goals*  
*Player name (Team name)_*  
*Another player name (Another team name)_*  
*another number of goals_*  
*Some other player name (Team name)_*  
*Another player name (Another team name)_*  
*Yet another player name (Some other team)_*  

For example, this is an excerpt from the file **pl_2024_25_top_scorer.txt**

```txt
29
Mohamed Salah (Liverpool)
23
Alexander Isak (Newcastle)
22
Erling Haaland (Manchester City)
20
Chris Wood (Nottingham Forest)
Bryan Mbeumo (Brentford)
```

Write a Python program which inputs a filename and uses the `re` module to determine a display the following based on the data in the file:

The name of the Top Scorer

The name of the team with the most goals in the file

The name of the team with the most players in the file

For example:

| Input                       | Result                                          |
|-----------------------------|-------------------------------------------------|
| `pl_2026_27_top_scorer.txt` | `Enter the filename: pl_2026_27_top_scorer.txt` |
|                             | `Top Scorer: Erling Haaland`                    |
|                             | `Team with most goals: Chelsea`                 |
|                             | `Team with most players: Brighton`              |
| `pl_2025_26_top_scorer.txt` | `Enter the filename: pl_2025_26_top_scorer.txt` |
|                             | `Top Scorer: Erling Haaland`                    |
|                             | `Team with most goals: Manchester City`         |
|                             | `Team with most players: Liverpool`             |
| `pl_2024_25_top_scorer.txt` | `Enter the filename: pl_2024_25_top_scorer.txt` |
|                             | `Top Scorer: Mohamed Salah`                     |
|                             | `Team with most goals: Liverpool`               |
|                             | `Team with most players: Liverpool`             |
| `pl_2019_20_top_scorer.txt` | `Enter the filename: pl_2019_20_top_scorer.txt` |
|                             | `Top Scorer: Jamie Vardy`                       |
|                             | `Team with most goals: Man City`                |
|                             | `Team with most players: Man City`              |

Starting code:

```python
import re
```

### Answer 5

```py
"""
Answer 5
Reads a top scorers file and shows the top scorer, the team with the most
goals and the team with the most players.
"""

import re
from dataclasses import dataclass, field

GOALS_PATTERN = r"\d+"
PLAYER_PATTERN = r"^([^(]+) \(([^)]+)\)"


@dataclass
class Stats:
    """Running totals for the top scorer,
    and for goals and players per team."""

    top_player: str = ""
    top_player_goals: int = 0
    team_goals: dict[str, int] = field(default_factory=dict)
    team_players: dict[str, int] = field(default_factory=dict)

    def process_team_player(self, player: str, team: str, goals: int) -> None:
        """Update team totals and top scorer."""
        self.team_goals[team] = self.team_goals.get(team, 0) + goals
        self.team_players[team] = self.team_players.get(team, 0) + 1

        if goals > self.top_player_goals:
            self.top_player_goals = goals
            self.top_player = player


def get_file_contents(filename: str) -> str:
    """Read and return the full contents of the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.read()


def calc_stats(contents: str) -> tuple[str, str, str]:
    """Return top scorer, team with most goals, and team with most players."""
    stats = Stats()
    goals_pattern = re.compile(GOALS_PATTERN)
    player_pattern = re.compile(PLAYER_PATTERN)
    goals = 0

    for line in contents.splitlines():
        line = line.strip()
        if re.fullmatch(goals_pattern, line):
            goals = int(line)
            continue
        match = re.search(player_pattern, line)
        if match:
            stats.process_team_player(match.group(1), match.group(2), goals)

    best_goals_team = max(stats.team_goals, key=stats.team_goals.get)
    best_players_team = max(stats.team_players, key=stats.team_players.get)

    return stats.top_player, best_goals_team, best_players_team


def main() -> None:
    """Main function."""
    filename = input("Enter the filename: ")
    contents = get_file_contents(filename)
    top_player, best_goals_team, best_players_team = calc_stats(contents)

    print(f"Top Scorer: {top_player}")
    print(f"Team with most goals: {best_goals_team}")
    print(f"Team with most players: {best_players_team}")


if __name__ == "__main__":
    main()
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)

## Downloadable code

| Python file                                                                                                        | Check     |
|--------------------------------------------------------------------------------------------------------------------|-----------|
| [![py] week-09-regex-coderunner-solution-01.py](../python/answer-snippets/week-09-regex-coderunner-solution-01.py) | Syntax OK |
| [![py] week-09-regex-coderunner-solution-02.py](../python/answer-snippets/week-09-regex-coderunner-solution-02.py) | Syntax OK |

