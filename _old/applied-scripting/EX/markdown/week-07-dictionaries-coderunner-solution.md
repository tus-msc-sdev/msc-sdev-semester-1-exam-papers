# Dictionaries and datetime · CodeRunner: Solution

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

[q-link]: <week-07-dictionaries-coderunner-paper.md>
[s-link]: <week-07-dictionaries-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928474>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

Secret Santa is a gift-giving tradition in which each member of a group is randomly allocated another member to give a gift to. In Ireland it’s also referred to as Kris Kringel or Kris Kindle (<https://en.wikipedia.org/wiki/Secret_Santa>) Each person gives and receives exactly one gift. No person should give to themselves.

Write a Python function **allocate_secret_santa2()** which takes a list of names as parameter and returns a dictionary representing a valid Secret Santa allocation using Version 2 of the algorithm from this week's class, as follows:

```sudo
Shuffle the list of givers
Create an empty dictionary
For each index,name in the list except the last
    Insert the current name with the next name as a key-value pair in the dictionary
Insert the last name with the first name as a key-value pair in the dictionary
```

Important: You must use **shuffle()** which has been imported from the module **random**

For example:

| Test                                                                                                              | Result    |
|-------------------------------------------------------------------------------------------------------------------|-----------|
| `# 3 names, Allocation 1`                                                                                         | `Correct` |
| `from random import seed; seed(1)`                                                                                |           |
| `names = ['Curly', 'Larry', 'Moe']`                                                                               |           |
| `my_allocation =  {'Larry': 'Moe', 'Moe': 'Curly', 'Curly': 'Larry'}`                                             |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |
| `# 3 names, Allocation 2`                                                                                         | `Correct` |
| `from random import seed; seed(10)`                                                                               |           |
| `names = ['Curly', 'Larry', 'Moe']`                                                                               |           |
| `my_allocation =  {'Larry': 'Curly', 'Curly': 'Moe', 'Moe': 'Larry'}`                                             |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |
| `# 4 names, Allocation 1`                                                                                         | `Correct` |
| `from random import seed; seed(20)`                                                                               |           |
| `names = ['Ashok', 'Bláthnaid', 'Carla', 'Dawid']`                                                                |           |
| `my_allocation =  {'Carla': 'Ashok', 'Ashok': 'Dawid', 'Dawid': 'Bláthnaid', 'Bláthnaid': 'Carla'}`               |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |
| `# 4 names, Allocation 2`                                                                                         | `Correct` |
| `from random import seed; seed(30)`                                                                               |           |
| `names = ['Ashok', 'Bláthnaid', 'Carla', 'Dawid']`                                                                |           |
| `my_allocation =  {'Bláthnaid': 'Ashok', 'Ashok': 'Dawid', 'Dawid': 'Carla', 'Carla': 'Bláthnaid'}`               |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |
| `# 5 names, Allocation 1`                                                                                         | `Correct` |
| `from random import seed; seed(40)`                                                                               |           |
| `names = ['Chico', 'Harpo', 'Gummo', 'Groucho', 'Zeppo']`                                                         |           |
| `my_allocation =  {'Gummo': 'Harpo', 'Harpo': 'Zeppo', 'Zeppo': 'Chico', 'Chico': 'Groucho', 'Groucho': 'Gummo'}` |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |
| `# 5 names, Allocation 2`                                                                                         | `Correct` |
| `from random import seed; seed(50)`                                                                               |           |
| `names = ['Chico', 'Harpo', 'Gummo', 'Groucho', 'Zeppo']`                                                         |           |
| `my_allocation =  {'Zeppo': 'Chico', 'Chico': 'Harpo', 'Harpo': 'Gummo', 'Gummo': 'Groucho', 'Groucho': 'Zeppo'}` |           |
| `print("Correct" if my_allocation == allocate_secret_santa2(names) else f"Incorrect")`                            |           |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 1

```py
"""Allocate Secret Santa gift givers to receivers using a single shuffled cycle."""

from random import shuffle


def match_in_circle(keys: list[str]) -> dict[str, str]:
    """Match each key to the one after it, and the last key back to the first.

    Takes a list of keys and returns a dictionary of matches, so the matches
    form a closed circle. Fewer than two keys cannot form a circle, so an empty
    dictionary is returned.

    Example:
        match_in_circle(["A", "B", "C"])
        returns {"A": "B", "B": "C", "C": "A"}
    """
    if len(keys) < 2:
        return {}

    matches: dict[str, str] = {}
    for index in range(len(keys) - 1):
        matched_key = keys[index + 1]
        key = keys[index]
        matches[key] = matched_key

    matches[keys[-1]] = keys[0]

    return matches


def allocate_secret_santa2(names: list[str]) -> dict[str, str]:
    """Return a dictionary mapping each secret Santa to a receiver."""
    secret_santas = names.copy()
    shuffle(secret_santas)

    return match_in_circle(secret_santas)

```

### Question 2

*Letter Frequency Analysis* involves determining the relative frequencies of the letters of the alphabet in written text.

Write a Python function **get_percent_letter_frequencies()** which takes a single string parameter representing the name of file containing text and returns a dictionary containing the lowercase letters as *keys* and the percentage frequencies of the letters in the text as *values*. Don't round the values; the CodeRunner test will display the percentages to 1 decimal place.

One approach is:

```sudo
Open the file for reading using the encoding="Latin-1"
Read in the entire contents of the file as a string and convert to lowercase
Create an empty dictionary called frequencies
For each letter in the lowercase alphabet
    Count the frequency of the letter in the text and insert the letter and the frequency into the dictionary
Calculate the total values in the frequencies dictionary
Create an empty dictionary called percentages
For each letter in the frequencies dictionary
    Calculate the percentage frequency of the letter and insert the letter and the percentage into the percentages dictionary
Return the percentages dictionary
```

For example:

| Test                                                                   | Result             |
|------------------------------------------------------------------------|--------------------|
| `percent_frequencies = get_percent_letter_frequencies("Carmilla.txt")` | `Letter Frequency` |
| `print("Letter Frequency")`                                            | `  a     8.3`      |
| `for letter in sorted(percent_frequencies):`                           | `  b     1.3`      |
| `    print(f"{letter:^5}{percent_frequencies.get(letter):^9.1f}")`     | `  c     2.7`      |
|                                                                        | `  d     4.6`      |
|                                                                        | `  e    12.6`      |
|                                                                        | `  f     2.1`      |
|                                                                        | `  g     2.1`      |
|                                                                        | `  h     5.7`      |
|                                                                        | `  i     7.1`      |
|                                                                        | `  j     0.1`      |
|                                                                        | `  k     0.8`      |
|                                                                        | `  l     4.1`      |
|                                                                        | `  m     2.8`      |
|                                                                        | `  n     6.8`      |
|                                                                        | `  o     7.4`      |
|                                                                        | `  p     1.8`      |
|                                                                        | `  q     0.1`      |
|                                                                        | `  r     6.2`      |
|                                                                        | `  s     6.1`      |
|                                                                        | `  t     8.6`      |
|                                                                        | `  u     3.0`      |
|                                                                        | `  v     1.0`      |
|                                                                        | `  w     2.3`      |
|                                                                        | `  x     0.2`      |
|                                                                        | `  y     2.3`      |
|                                                                        | `  z     0.0`      |
| `percent_frequencies = get_percent_letter_frequencies("Dracula.txt")`  | `Letter Frequency` |
| `print("Letter Frequency")`                                            | `  a     7.9`      |
| `for letter in sorted(percent_frequencies):`                           | `  b     0.8`      |
| `    print(f"{letter:^5}{percent_frequencies.get(letter):^9.1f}")`     | `  c     3.0`      |
|                                                                        | `  d     3.4`      |
|                                                                        | `  e    15.3`      |
|                                                                        | `  f     1.0`      |
|                                                                        | `  g     0.8`      |
|                                                                        | `  h     0.9`      |
|                                                                        | `  i     7.4`      |
|                                                                        | `  j     1.0`      |
|                                                                        | `  k     0.0`      |
|                                                                        | `  l     5.4`      |
|                                                                        | `  m     3.5`      |
|                                                                        | `  n     7.3`      |
|                                                                        | `  o     5.7`      |
|                                                                        | `  p     2.9`      |
|                                                                        | `  q     1.4`      |
|                                                                        | `  r     7.1`      |
|                                                                        | `  s     8.4`      |
|                                                                        | `  t     7.1`      |
|                                                                        | `  u     6.9`      |
|                                                                        | `  v     2.0`      |
|                                                                        | `  w     0.0`      |
|                                                                        | `  x     0.3`      |
|                                                                        | `  y     0.3`      |
|                                                                        | `  z     0.2`      |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 2

```py
"""Calculate the percentage frequency of each letter in a text file."""

from string import ascii_lowercase


def calculate_frequencies(text: str) -> dict[str, int]:
    """Return the number of times each lowercase letter appears in the text."""
    frequencies: dict[str, int] = {}
    for letter in ascii_lowercase:
        frequencies[letter] = text.count(letter)

    return frequencies


def calculate_percentages(frequencies: dict[str, int]) -> dict[str, float]:
    """Return each letter's frequency as a percentage of the total."""
    total = sum(frequencies.values())

    percentages: dict[str, float] = {}
    for letter, count in frequencies.items():
        percentages[letter] = 100 * count / total

    return percentages


def get_percent_letter_frequencies(filename: str) -> dict[str, float]:
    """Return the percentage frequency of each lowercase letter in a text file."""
    latin_encoding = "Latin-1"

    with open(filename, encoding=latin_encoding) as file:
        text = file.read().lower()

    return calculate_percentages(calculate_frequencies(text))
```

### Question 3

The file **trolleywatch.csv** contains information on the number of patients waiting for a hospital bed over a 5 day period. The following is an excerpt from the file:

| Date       | Hospital                                     | Region  | Trolley | Ward | Patients |
|------------|----------------------------------------------|---------|--------:|-----:|---------:|
| 25/11/2019 | Beaumont Hospital                            | Eastern |      10 |   12 |       22 |
| 25/11/2019 | Children's University Hospital Temple Street | Eastern |      10 |    0 |       10 |
| 25/11/2019 | Connolly Hospital Blanchardstown             | Eastern |       6 |    6 |       12 |
| 25/11/2019 | Mater Misericordiae University Hospital      | Eastern |      27 |    0 |       27 |
| 25/11/2019 | Naas General Hospital                        | Eastern |      24 |    4 |       28 |

Write a program which inputs the name of the file and uses a dictionary to determine and display:

- the number of hospitals
- the hospital with the most patients, and
- the number of patients in that hospital (aggregating over all five dates).

For this exercise, treat the dates as *strings*; you don't need to use the **datetime** module. Don't worry about exception handling.

To get the *key* associated with the maximum value in a **dictionary**, use **max(dictionary,key=dictionary.get)**

For example:

| Test                                   | Input               | Result                                                      |
|----------------------------------------|---------------------|-------------------------------------------------------------|
| `# Actual Data from November 2019`     | `trolleywatch.csv`  | `Enter the filename: trolleywatch.csv`                      |
|                                        |                     | `Number of hospitals: 32`                                   |
|                                        |                     | `Hospital with most patients: University Hospital Limerick` |
|                                        |                     | `Number of patients: 354`                                   |
| `# Fabricated Data from November 2026` | `trolleywatch2.csv` | `Enter the filename: trolleywatch2.csv`                     |
|                                        |                     | `Number of hospitals: 21`                                   |
|                                        |                     | `Hospital with most patients: Cork University Hospital`     |
|                                        |                     | `Number of patients: 280`                                   |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 3

```py
"""Find the hospital with the most patients across all dates in a CSV file."""

import csv


def read_rows(filename: str) -> list[list[str]]:
    """Return the data rows of a CSV file, without the header row."""
    with open(filename, newline="") as file:
        reader = csv.reader(file)
        next(reader)
        return list(reader)


def count_patients_by_hospital(hospital_rows: list[list[str]]) -> dict[str, int]:
    """Return the total number of patients for each hospital."""
    hospital_index = 1
    patients_index = 5

    patients_by_hospital: dict[str, int] = {}
    for hospital_row in hospital_rows:
        hospital = hospital_row[hospital_index]
        patients = int(hospital_row[patients_index])

        if hospital not in patients_by_hospital:
            patients_by_hospital[hospital] = patients
        else:
            patients_by_hospital[hospital] += patients

    return patients_by_hospital


def main() -> None:
    """Main menu."""
    filename = input("Enter the filename: ")
    hospital_rows = read_rows(filename)
    patients_by_hospital = count_patients_by_hospital(hospital_rows)

    busiest_hospital = max(patients_by_hospital, key=patients_by_hospital.get)

    print(f"Number of hospitals: {len(patients_by_hospital)}")
    print(f"Hospital with most patients: {busiest_hospital}")
    print(f"Number of patients: {patients_by_hospital[busiest_hospital]}")


if __name__ == "__main__":
    main()
```

### Question 4

A series of files have been generated containing information from a web server log file. Each file contains the dates, times and web status codes associated with requests to the web server on specific days, for example:

```text
02/Nov/2023:00:48:21 200
02/Nov/2023:02:08:29 200
02/Nov/2023:02:42:02 200
02/Nov/2023:03:58:46 200
02/Nov/2023:03:58:47 200
02/Nov/2023:05:00:06 404
02/Nov/2023:05:23:34 404
```

Write a function **get_status_codes()** to determine the frequencies of the web status codes in a file.

The function should:

- take a single parameter representing a filename
- return a *dictionary* containing the status codes and their corresponding frequencies in the file

One approach is:

```sudo
Create an empty dictionary
Open the file
For each line
    Split line into components (this is not a csv file)
    If status_code not in dictionary
        Insert status_code into dictionary as key with value 1
    Otherwise
        Add 1 to the value for the this status_code (as key)
return the dictionary
```

Notes:

1. Don't worry about exception handling for this function.
2. You don't need to process the dates/times.
3. Only include the function code; CodeRunner will test the function for you.

For example:

| Test                                                          | Result           |
|---------------------------------------------------------------|------------------|
| `# Thursday 2nd November 2023`                                | `Code Frequency` |
| `status_codes_dict = get_status_codes("access_20231102.txt")` | `200     516`    |
| `print("Code", "Frequency")`                                  | `404      51`    |
| `for code in sorted(status_codes_dict):`                      |                  |
| `    print(f"{str(code):6} {status_codes_dict[code]:>4}")`    |                  |
| `# Friday 3rd November 2023`                                  | `Code Frequency` |
| `status_codes_dict = get_status_codes("access_20231103.txt")` | `200     254`    |
| `print("Code", "Frequency")`                                  | `206     407`    |
| `for code in sorted(status_codes_dict):`                      | `404      50`    |
| `    print(f"{str(code):6} {status_codes_dict[code]:>4}")`    | `501       1`    |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 4

```py
"""Count the web status codes in a web server log file."""


def get_status_codes(filename: str) -> dict[int, int]:
    """Return a dictionary of each status code and how often it appears in the file."""
    status_index = 1

    frequencies: dict[int, int] = {}
    with open(filename) as file:
        for line in file:
            status_code = int(line.split()[status_index])

            if status_code not in frequencies:
                frequencies[status_code] = 1
            else:
                frequencies[status_code] += 1

    return frequencies
```

### Question 5

Write a function **get_next_birthday()** which

- takes a single string parameter representing someone’s date of birth in the format *dd/mm/YYYY*
- determines their next birthday
- returns a string representing their next birthday in the format *dd/mm/YYYY*

The function will need to:

- Convert the date of birth into a **date** object
- Get the current year
- Create a **date** object for their birthday *this* year
- If their birthday this year has passed, then
  - Create a **date** object for their birthday *next* year
- Return the birthday in the form dd/mm/YYYY

For example:

| Test                                                | Result                      |
|-----------------------------------------------------|-----------------------------|
| `# Catherine Connolly, President of Ireland`        | `Next birthday: 05/11/2027` |
| `birthday_string = get_next_birthday("5/11/1955")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Michael D Higgins, Former President of Ireland`  | `Next birthday: 18/04/2027` |
| `birthday_string = get_next_birthday("18/4/1941")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Mary Robinson, Former President`                 | `Next birthday: 21/05/2027` |
| `birthday_string = get_next_birthday("21/5/1944")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Jessie Buckley, Actress and Singer`              | `Next birthday: 28/12/2026` |
| `birthday_string = get_next_birthday("28/12/1989")` |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Israel Olatunde, Sprinter`                       | `Next birthday: 29/05/2027` |
| `birthday_string = get_next_birthday("29/5/2002")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Rhasidat Adeleke, Sprinter`                      | `Next birthday: 29/08/2027` |
| `birthday_string = get_next_birthday("29/8/2002")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |
| `# Jasprit Bumrah, Cricketer`                       | `Next birthday: 06/12/2026` |
| `birthday_string = get_next_birthday("6/12/1993")`  |                             |
| `print(f"Next birthday: {birthday_string}")`        |                             |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 5

```py
"""Work out someone's next birthday from their date of birth."""

import calendar
from datetime import date, datetime, timedelta


def is_february_29_in_normal_year(prior_date: date, target_year: int) -> bool:
    """Return True if the date is 29 February and the target year has no 29 February."""
    february = 2
    last_day = 29

    is_february_29 = prior_date.month == february and prior_date.day == last_day

    return is_february_29 and not calendar.isleap(target_year)


def get_date_in_year(prior_date: date, target_year: int) -> date:
    """Return the same day and month as a prior date, in the target year.

    In a normal year, 29 February becomes 1 March, as in Irish law.
    """
    if is_february_29_in_normal_year(prior_date, target_year):
        return date(target_year, 2, 28) + timedelta(days=1)

    return prior_date.replace(year=target_year)


def get_date_this_year(prior_date: date) -> date:
    """Return the same day and month as a prior date, in the current year."""
    return get_date_in_year(prior_date, date.today().year)


def get_next_anniversary(prior_date: date) -> date:
    """Return the next occurrence of a prior date's day and month, today or later."""
    date_this_year = get_date_this_year(prior_date)

    if date_this_year >= date.today():
        return date_this_year

    return get_date_in_year(prior_date, date.today().year + 1)


def get_next_birthday(dob_string: str) -> str:
    """Return the next birthday, as dd/mm/YYYY, for a date of birth in dd/mm/YYYY."""
    date_format = "%d/%m/%Y"

    date_of_birth = datetime.strptime(dob_string, date_format).date()
    next_birthday = get_next_anniversary(date_of_birth)

    return next_birthday.strftime(date_format)
```

### Question 6

Write a program which uses a dictionary to store details of birthdays and the people who share the birthdays. The dictionary *keys* should be a **date** object (representing the birthday), the dictionary *values* should be a **list** of the names of the people who have their birthday on that date.

The program should repeatedly display a menu allowing the user to:

- Add a birthday:
  - Input a person’s date of birth and name
  - Determine their next birthday
  - Insert birthday and name into dictionary
- Show the birthdays, in date order
- Quit

The function **get_next_birthday_date_obj(dob_string)** is available from the module **next_birthday_function**. It takes a string representing person's date of birth in the form dd/mm/YYYY and returns the **date** object representing their next birthday.

For example:

| Test                      | Input                 | Result                                                                                                    |
|---------------------------|-----------------------|-----------------------------------------------------------------------------------------------------------|
| `# Presidents of Ireland` | `a`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `Catherine Connolly`  | `Enter the person's name: Catherine Connolly`                                                             |
|                           | `5/11/1955`           | `Enter their date of birth: 5/11/1955`                                                                    |
|                           | `s`                   |                                                                                                           |
|                           | `a`                   | `[S]how [A]dd [Q]uit: s`                                                                                  |
|                           | `Michael D Higgins`   | `Birthdays`                                                                                               |
|                           | `18/4/1941`           | `2027-11-05: Catherine Connolly,`                                                                         |
|                           | `a`                   |                                                                                                           |
|                           | `Mary Robinson`       | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `21/5/1944`           | `Enter the person's name: Michael D Higgins`                                                              |
|                           | `a`                   | `Enter their date of birth: 18/4/1941`                                                                    |
|                           | `Mary McAleese`       |                                                                                                           |
|                           | `27/6/1951`           | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `s`                   | `Enter the person's name: Mary Robinson`                                                                  |
|                           | `q`                   | `Enter their date of birth: 21/5/1944`                                                                    |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           |                       | `Enter the person's name: Mary McAleese`                                                                  |
|                           |                       | `Enter their date of birth: 27/6/1951`                                                                    |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: s`                                                                                  |
|                           |                       | `Birthdays`                                                                                               |
|                           |                       | `2027-04-18: Michael D Higgins,`                                                                          |
|                           |                       | `2027-05-21: Mary Robinson,`                                                                              |
|                           |                       | `2027-06-27: Mary McAleese,`                                                                              |
|                           |                       | `2027-11-05: Catherine Connolly,`                                                                         |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: q`                                                                                  |
| `# The Simpsons & Others` | `a`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `Bart`                | `Enter the person's name: Bart`                                                                           |
|                           | `1/1/1980`            | `Enter their date of birth: 1/1/1980`                                                                     |
|                           | `a`                   |                                                                                                           |
|                           | `Homer`               | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `12/5/1951`           | `Enter the person's name: Homer`                                                                          |
|                           | `a`                   | `Enter their date of birth: 12/5/1951`                                                                    |
|                           | `Bruce Lee`           |                                                                                                           |
|                           | `27/11/1940`          | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `a`                   | `Enter the person's name: Bruce Lee`                                                                      |
|                           | `Jimi Hendrix`        | `Enter their date of birth: 27/11/1940`                                                                   |
|                           | `27/11/1942`          |                                                                                                           |
|                           | `a`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `Lisa`                | `Enter the person's name: Jimi Hendrix`                                                                   |
|                           | `9/5/1982`            | `Enter their date of birth: 27/11/1942`                                                                   |
|                           | `a`                   |                                                                                                           |
|                           | `Marge`               | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `19/3/1953`           | `Enter the person's name: Lisa`                                                                           |
|                           | `s`                   | `Enter their date of birth: 9/5/1982`                                                                     |
|                           | `q`                   |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           |                       | `Enter the person's name: Marge`                                                                          |
|                           |                       | `Enter their date of birth: 19/3/1953`                                                                    |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: s`                                                                                  |
|                           |                       | `Birthdays`                                                                                               |
|                           |                       | `2026-11-27: Bruce Lee, Jimi Hendrix,`                                                                    |
|                           |                       | `2027-01-01: Bart,`                                                                                       |
|                           |                       | `2027-03-19: Marge,`                                                                                      |
|                           |                       | `2027-05-09: Lisa,`                                                                                       |
|                           |                       | `2027-05-12: Homer,`                                                                                      |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: q`                                                                                  |
| `# People from History`   | `a`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `Narendra Dabholkar`  | `Enter the person's name: Narendra Dabholkar`                                                             |
|                           | `1/11/1945`           | `Enter their date of birth: 1/11/1945`                                                                    |
|                           | `a`                   |                                                                                                           |
|                           | `Arun Kolatkar`       | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `1/11/1932`           | `Enter the person's name: Arun Kolatkar`                                                                  |
|                           | `a`                   | `Enter their date of birth: 1/11/1932`                                                                    |
|                           | `Oliver Plunkett`     |                                                                                                           |
|                           | `1/11/1629`           | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `a`                   | `Enter the person's name: Oliver Plunkett`                                                                |
|                           | `Catherine Jagellion` | `Enter their date of birth: 1/11/1629`                                                                    |
|                           | `1/11/1526`           |                                                                                                           |
|                           | `a`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           | `Benvenuto Cellini`   | `Enter the person's name: Catherine Jagellion`                                                            |
|                           | `1/11/1500`           | `Enter their date of birth: 1/11/1526`                                                                    |
|                           | `s`                   |                                                                                                           |
|                           | `q`                   | `[S]how [A]dd [Q]uit: a`                                                                                  |
|                           |                       | `Enter the person's name: Benvenuto Cellini`                                                              |
|                           |                       | `Enter their date of birth: 1/11/1500`                                                                    |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: s`                                                                                  |
|                           |                       | `Birthdays`                                                                                               |
|                           |                       | `2027-11-01: Narendra Dabholkar, Arun Kolatkar, Oliver Plunkett, Catherine Jagellion, Benvenuto Cellini,` |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: q`                                                                                  |
| `# Quit`                  | `q`                   | `[S]how [A]dd [Q]uit: q`                                                                                  |
| `# Show then Quit`        | `s`                   | `[S]how [A]dd [Q]uit: s`                                                                                  |
|                           | `q`                   | `No birthdays recorded`                                                                                   |
|                           |                       |                                                                                                           |
|                           |                       | `[S]how [A]dd [Q]uit: q`                                                                                  |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 6

```py
"""Store birthdays in a dictionary and display them in date order."""

from datetime import date

from next_birthday_function import get_next_birthday_date_obj


def add_birthday(birthdays: dict[date, list[str]]) -> None:
    """Read a name and date of birth, then record the person's next birthday."""
    name = input("Enter the person's name: ")
    dob_string = input("Enter their date of birth: ")

    next_birthday = get_next_birthday_date_obj(dob_string)
    birthdays.setdefault(next_birthday, []).append(name)


def show_birthdays(birthdays: dict[date, list[str]]) -> None:
    """Display the birthdays in date order, or a message if there are none."""
    if not birthdays:
        print("No birthdays recorded")
        return

    print("Birthdays")
    for birthday in sorted(birthdays):
        names = ", ".join(birthdays[birthday])
        print(f"{birthday}: {names},")


def main() -> None:
    """Run the birthday menu until the user quits."""
    menu_prompt = "[S]how [A]dd [Q]uit: "
    show_choice = "s"
    add_choice = "a"
    quit_choice = "q"
    birthdays: dict[date, list[str]] = {}

    while True:
        choice = input(menu_prompt).lower()

        if choice == quit_choice:
            return

        if choice == add_choice:
            add_birthday(birthdays)
        elif choice == show_choice:
            show_birthdays(birthdays)

        print()


if __name__ == "__main__":
    main()
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
