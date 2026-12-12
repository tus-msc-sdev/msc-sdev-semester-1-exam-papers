# SCRP09005 Applied Scripting: Winter Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_2023_2024_Exam_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-----------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                  |                    |                     |
| **Created** | Nov 3, 2023 - 12:48:45                                    |                    |                     |
|             |                                                           |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2023-2024-applied-scripting-scrp09005-winter-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2023-2024-applied-scripting-scrp09005-winter-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2023-2024-applied-scripting-scrp09005-winter-solution.py](../python/2023-2024-applied-scripting-scrp09005-winter-solution.py).
> The paper on its own: [179-scrp09005-37758-2023-2024-exam](2023-2024-applied-scripting-scrp09005-winter-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2023-2024-applied-scripting-scrp09005-winter-solution.py](../python/2023-2024-applied-scripting-scrp09005-winter-solution.py). They reproduce the paper's sample outputs, including Question 2's birthday table, from the module's own `happiness.csv` and `earthquakes.log`.

> [!WARNING]
> The official Question 2 solution is for a different question: it manages *subscriptions* and *renewal dates* where the paper asks for *birthdays*. It's the [Autumn repeat 2023/24](2023-2024-applied-scripting-scrp09005-repeat-paper.md) paper's Question 2, and this paper's birthdays program was printed in [that paper's solutions](2023-2024-applied-scripting-scrp09005-repeat-solution.md#answer-2): the two answers were swapped. See also the [corrected Question 2](#q-2-corrected).

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2023/2024**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37758 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[10 Marks]**

**1.** A pangram is a phrase which uses every letter of the alphabet at least once, for example:

> The quick brown fox jumps over the lazy dog

Write a Python function which checks whether or not a phrase is a pangram. The function should take a single string parameter representing a phrase and should return a boolean value indicating whether or not the phrase is a pangram. Include a suitable documentation string for this function. For this part, you may only import `ascii_lowercase` from the `string` module.

**2.** A palindrome is a word or phrase that reads the same backwards as forwards, ignoring case, punctuation and spaces, for example: *A man, a plan, a canal - Panama!*

A perfect palindrome is a word or phrase that reads the same backwards as forwards, ignoring case, but including spaces and punctuation, for example: *Rats live on no evil star*

Write a Python function which checks if a word/phrase is a palindrome. The function should take two parameters:

- A string representing the word or phrase to be checked
- An optional boolean parameter indicating whether or not it should check for a perfect palindrome; this should default to `False`.

The function should return a boolean value indicating whether or not the phrase is a palindrome. Include a suitable documentation string for this function.

### Answer 1.a

```python
from string import ascii_lowercase

def is_pangram(text):
    """
    Determine whether or not a string is a pangram,
    a sentence using every letter of a given alphabet at least once.

    Parameters
    ----------
    text : str
        The string to be checked.

    Returns
    -------
    bool
        True if the string is a pangram, False otherwise.
    """
    text = text.lower()
    for letter in ascii_lowercase:
        if letter not in text:
            return False
    else:
        return True

def is_palindrome(text, perfect=False):
    """
    Determine whether or not a string is a palindrome, a word or
    phrase that reads the same backwards as forwards

    Parameters
    ----------
    text : str
        The string to be checked.
    perfect : bool, optional
        Whether or not it should be checked as a perfect palindrome.
        The default is False.

    Returns
    -------
    bool
        True if the string is a pangram, False otherwise.
    """
    text = text.lower()
    if perfect:
        return text == text[::-1]
    else:
        alpha_text = ""
        # check each character of the original text
        for character in text:
            # if the character is a letter then add it
            if character.isalpha():
                alpha_text += character
        return alpha_text == alpha_text[::-1]
```

> [!NOTE]
> The palindrome docstring's "Returns" says "pangram". It should say "palindrome".

### Question 1.b

**[4 Marks]**

Write a Python program which repeatedly prompts for a word/phrase, and uses the functions from part (a) to check whether or not the input is a pangram or a palindrome, until the user chooses to quit.

### Answer 1.b

```python
if __name__ == "__main__":
    while True:
        response = input("\nEnter a word or phrase, or q to quit: ")
        if response.lower()[0] == "q":
            break
        else:
            if is_palindrome(response, True):
                print("This is a perfect palindrome")
            elif is_palindrome(response, False):
                print("This is a palindrome")
            else:
                print("This is not a palindrome")
            if is_pangram(response):
                print("This is a pangram")
            else:
                print("This is not a pangram")
```

> [!NOTE]
> **Correction:** `response.lower()[0] == "q"` quits on any phrase starting with q ("Quick brown...") and crashes with `IndexError` on an empty input. Compare the whole input: `if response.lower() == "q":`.

### Question 1.c

**[6 Marks]**

For Part (c) you may only import the pytest module and the functions from Part (a).

**1.** Write PyTest unit tests for the function in Part (a)(i), with the following inputs:

| Phrase                                    |
|-------------------------------------------|
| The quick brown fox jumps over a lazy dog |
| The quick brown fox jumps over a dog      |

**2.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs:

| Phrase                           | Check if Perfect?        |
|----------------------------------|--------------------------|
| Rats live on no evil star        | True                     |
| A man, a plan, a canal - Panama! | True                     |
| A man, a plan, a canal - Panama! | False                    |
| A man, a plan, a canal - Panama! | (parameter not provided) |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

**Sample Output**

Fig 1: Sample Output from Question 1(b)

```text
Enter a word or phrase, or q to quit: Rats live on no evil star
This is a perfect palindrome
This is not a pangram

Enter a word or phrase, or q to quit: A man, a plan, a canal - Panama!
This is a palindrome
This is not a pangram

Enter a word or phrase, or q to quit: Was it a cat or a cat I saw?
This is not a palindrome
This is not a pangram

Enter a word or phrase, or q to quit: The quick brown fox jumps over a lazy dog
This is not a palindrome
This is a pangram

Enter a word or phrase, or q to quit: q
```

### Answer 1.c

```python
from q1_palindrome_pangram import is_palindrome, is_pangram
import pytest

def test_is_palindrome():
    assert is_palindrome("Rats live on no evil star", True) == True
    assert is_palindrome("A man, a plan, a canal - Panama", True) == False
    assert is_palindrome("A man, a plan, a canal - Panama", False) == True
    assert is_palindrome("A man, a plan, a canal - Panama") == True

def test_is_pangram():
    assert is_pangram("The quick brown fox jumps over a lazy dog") == True
    assert is_pangram("The quick brown fox jumps over a dog") == False

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

## Question 2

**[Total Marks: 20]**

Write a Python program which manages people's birthdays using the `datetime` and `shelve` modules, as follows:

### Question 2.a

**[3 Marks]**

**1.** Import the `datetime` and `shelve` modules. You may not import anything else.

**2.** Use a context manager to open a shelve file. The shelve file will use a person's name as the key and a date object corresponding the person's date of birth as the value.

**3.** Use a repeating menu to provide the following choices: Add, Remove, Display, Clear and Quit.

### Answer 2.a

```python
import datetime
import shelve

with shelve.open("subscriptions") as subscriptions:
    while True:
        choice = input("\n[A]dd [R]emove [D]isplay [C]lear [Q]uit: ")
```

### Question 2.b

**[4 Marks]**

Provide code to process the Add choice:

- Input the person's name
- If the person already exists in the shelve file, then display a suitable message;
- Otherwise input the person's date of birth in the format dd/mm/yyyy, convert it to a date object and insert the name and date into the shelve file, and display a suitable message.

### Answer 2.b

```python
        if choice.lower()[0] == "a":
            name = input("Enter the service's name: ")
            if name in subscriptions:
                print("The service already exists in the system")
                continue
            date_string = input("Enter the original subscription date in the form dd/mm/YYYY: ")
            # Convert the date into a date object
            date_obj = datetime.datetime.strptime(date_string, "%d/%m/%Y")
            # insert the details into the dictionary
            subscriptions[name] = date_obj
            print("Added", name, "with Date", date_string)
```

### Question 2.c

**[2 Marks]**

Provide code to process the Remove choice:

- Input the person's name
- If the person does not exist in the shelve file, then display a suitable message;
- Otherwise remove the person from the shelve file, and display a suitable message.

### Answer 2.c

```python
        elif choice.lower()[0] == "r":
            name = input("Enter the service's name: ")
            if name not in subscriptions:
                print("The name does not exist in the system")
                continue
            del subscriptions[name]
            print("Removed", name)
```

### Question 2.d

**[9 Marks]**

Provide code to process the Display choice:

- If there are no entries in the shelve file, then display a suitable message;
- Otherwise display the details of the people in the shelve file, in alphabetical order by name:
  - The person's name
  - The person's next birthday
  - The number of days until the person's next birthday
  - The person's age at their next birthday

### Answer 2.d

```python
        elif choice.lower()[0] == "d":
            if subscriptions:
                # Get today, and from that get the current year
                today = datetime.date.today()
                this_year = today.year
                print("Name       Next Renewal   Days until renewal   Years subscribed")
                # Determine each service's next renewal, given the original subscription date
                for name in sorted(subscriptions):
                    date_obj = subscriptions[name]
                    # Create a date object for the renewal date this year
                    renewal = datetime.date(this_year, date_obj.month, date_obj.day)
                    # If the renewal date this year has passed, then
                    if today > renewal:
                        # Create the renewal date using next year
                        renewal = datetime.date(this_year + 1, date_obj.month, date_obj.day)
                    # days til next renewal
                    days_until = (renewal - today).days
                    # number of years subscribed
                    years = renewal.year - date_obj.year
                    # Display the renewal date as dd/mm/YYYY, the number of days until, and the years subscribed
                    print(f"{name:10} {renewal.strftime('%d/%m/%Y')} {days_until:>15} {years:>20}")
            else:
                print("No subscriptions available")
```

### Question 2.e

**[1 Mark]**

Provide code to process the Clear choice, which involves deleting the contents of the shelve file, and display a suitable message.

### Answer 2.e

```python
        elif choice.lower()[0] == "c":
            subscriptions.clear()
            print("Deleted all entries")
```

### Question 2.f

**[1 Mark]**

Provide code to process the Quit choice, which involves exiting the repeating menu loop, and display a suitable message.

**Sample Output**

Fig 2-1: Sample Output from Question 2

```text
[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Mam
Enter the date of birth in the form dd/mm/YYYY: 10/9/1963
Added Mam with Date of Birth 10/9/1963

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Mam
The name already exists in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Maria
Enter the date of birth in the form dd/mm/YYYY: 7/12/2000
Added Maria with Date of Birth 7/12/2000

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Tadhg
Enter the date of birth in the form dd/mm/YYYY: 15/3/1993
Added Tadhg with Date of Birth 15/3/1993

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the person's name: Sari
Enter the date of birth in the form dd/mm/YYYY: 8/5/1998
Added Sari with Date of Birth 8/5/1998

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next birthday    Days until birthday     Age next birthday
Mam         10/09/2023            122                     60
Maria       07/12/2023            210                     23
Sari        08/05/2024            363                     26
Tadhg       15/03/2024            309                     31

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the person's name: Marie
The name does not exist in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the person's name: Maria
Removed Maria

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next birthday    Days until birthday     Age next birthday
Mam         10/09/2023            122                     60
Sari        08/05/2024            363                     26
Tadhg       15/03/2024            309                     31

[A]dd [R]emove [D]isplay [C]lear [Q]uit: c
Deleted all entries

[A]dd [R]emove [D]isplay [C]lear [Q]uit: q
Goodbye
```

### Answer 2.f

```python
        elif choice.lower()[0] == "q":
            print("Goodbye")
            break
```

**Q 2 corrected**

The logic carries over: the next birthday is a renewal date, and the age at the next birthday is "years subscribed". What changes is the names and messages, and the paper asks for a **date** object, where `datetime.datetime.strptime(...)` alone gives a datetime. Tested against Figure 2-1's dates (run on 11 May 2023, the figure's day counts all match):

```python
import datetime
import shelve

with shelve.open("birthdays") as birthdays:
    while True:
        choice = input("\n[A]dd [R]emove [D]isplay [C]lear [Q]uit: ").strip().lower()
        if choice == "a":
            name = input("Enter the person's name: ")
            if name in birthdays:
                print("The name already exists in the system")
                continue
            date_string = input("Enter the date of birth in the form dd/mm/YYYY: ")
            birthdays[name] = datetime.datetime.strptime(date_string, "%d/%m/%Y").date()
            print("Added", name, "with Date of Birth", date_string)
        elif choice == "r":
            name = input("Enter the person's name: ")
            if name not in birthdays:
                print("The name does not exist in the system")
                continue
            del birthdays[name]
            print("Removed", name)
        elif choice == "d":
            if not birthdays:
                print("No birthdays stored")
                continue
            today = datetime.date.today()
            print(f"{'Name':10}{'Next birthday':>14}{'Days until birthday':>22}{'Age next birthday':>20}")
            for name in sorted(birthdays):
                date_of_birth = birthdays[name]
                birthday = date_of_birth.replace(year=today.year)
                if birthday < today:
                    birthday = birthday.replace(year=today.year + 1)
                days = (birthday - today).days
                age = birthday.year - date_of_birth.year
                print(f"{name:10}{birthday.strftime('%d/%m/%Y'):>14}{days:>22}{age:>20}")
        elif choice == "c":
            birthdays.clear()
            print("Deleted all entries")
        elif choice == "q":
            print("Goodbye")
            break
```

## Question 3

**[Total Marks: 20]**

The file `happiness.csv` is a comma-separated-values file containing data for each country based on the World Happiness Report. Here is an excerpt:

Figure 3-1: Excerpt of the happiness.csv file

| Country     | Region                          | Happiness | Economy |
|-------------|---------------------------------|-----------|---------|
| Afghanistan | Southern Asia                   | 3.575     | 0.31982 |
| Albania     | Central and Eastern Europe      | 4.959     | 0.87867 |
| Algeria     | Middle East and Northern Africa | 5.605     | 0.93929 |
| Angola      | Sub-Saharan Africa              | 4.033     | 0.75778 |
| Argentina   | Latin America and Caribbean     | 6.574     | 1.05351 |

It contains 4 columns, as follows:

| Column    | Meaning                                                        |
|-----------|----------------------------------------------------------------|
| Country   | The name of the country                                        |
| Region    | The region to which the country belongs                        |
| Happiness | The happiness score for the country                            |
| Economy   | The economy score for the country, based on the GDP per capita |

Write a Python program to visualise the data, as follows:

### Question 3.a

**[2 Marks]**

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other modules or features.

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Answer 3.a

```python
import matplotlib.pyplot as plt

try:
    with open("happiness.csv") as data_file:
except FileNotFoundError:
    print("Unable to open the file happiness.csv")
```

### Question 3.b

**[2 Marks]**

Create the following data structures to store the data from the file:

- A dictionary associating each Region with the number of countries in the region.
- A dictionary associating each Region with the total Happiness for each country in the region.
- A list for the Happiness values and a list for the Economy values.

### Answer 3.b

```python
region_freq_dict = {}
region_total_dict = {}
happiness_list = []
economy_list = []
```

### Question 3.c

**[7 Marks]**

**1.** Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 4 components and assign to 4 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; (you may assume that all values are in the correct format for converting).

**2.** Use a dictionary to store the average Happiness per country in each region.

### Answer 3.c

```python
        data_file.readline()
        for line in data_file:
            try:
                country, region, happiness, economy = line.strip().split(",")
                region_freq_dict[region] = region_freq_dict.get(region, 0) + 1
                region_total_dict[region] = region_total_dict.get(region, 0) + float(happiness)
                happiness_list.append(float(happiness))
                economy_list.append(float(economy))
            except ValueError:
                print("Line is not in suitable format:", line)

region_average_dict = {region: region_total_dict[region] / region_freq_dict[region]
                       for region in sorted(region_freq_dict)}
```

> [!NOTE]
> As in other years, Part (a)'s `with` has no body on its own. Part (c) goes inside it, and the structures from Part (b) go before it.

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in 3 rows and 1 columns, with dimensions 10" x 30".

**2.** Display a suitable title for the overall figure.

### Answer 3.d

```python
fig, ax = plt.subplots(2, 2, figsize=(10, 30))  # 1½ marks
fig.suptitle("Happiness Index")                  # ½ mark
```

### Question 3.e

**[7 Marks]**

Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A histogram of the Happiness values, using appropriate bins (intervals)
- A scatter plot of the Happiness values versus the Economy values.
- A bar chart of the average Happiness in each Region.

Fig 3-2: Sample Output from Part 3(e)

![Fig 3-2: Sample output from Part 3(e)](images/scrp09005-37758-2023-2024-exam-m-d928527/p07-1.png)

### Answer 3.e

```python
# Histogram - 3 marks
ax[0,0].set_title("Histogram of Happiness Scores")
ax[0,0].set_xlabel("Happiness Score")
ax[0,0].set_ylabel("Frequency")
intervals = range(0, 10)
ax[0,0].set_xticks(intervals)
ax[0,0].hist(happiness_list, ec="black", bins=intervals)

# Scatter plot - 2 marks
ax[1,0].set_title("Scatter plot of Happiness vs Economy")
ax[1,0].set_xlabel("Economy Score")
ax[1,0].set_ylabel("Happiness Score")
ax[1,0].scatter(economy_list, happiness_list, marker=".")

# Bar Chart - 2 marks
ax[2].set_title("Happiness by Region")
ax[2].set_xlabel("Happiness Score (Average by Country)")
ax[2].set_ylabel("Region")
ax[2].barh(list(region_average_dict.keys()), region_average_dict.values())
```

> [!NOTE]
> **Correction:** the paper asks for 3 rows and 1 column. `plt.subplots(2, 2)` gives a 2 x 2 grid, so `ax[2]` raises `IndexError`, and one panel is left empty. Use `fig, ax = plt.subplots(3, 1, figsize=(10, 30))` and index the axes as `ax[0]`, `ax[1]` and `ax[2]`.

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

Recorded Earthquakes are associated with an unique ID, which consists of two lower-case letters, followed by 4 digits, followed by any number of digits and/or lowercase letters, e.g. `ak0234jv9gdh`

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Earthquake ID.

### Answer 4.a

```python
import re                                                          # 0.5
# compile the regex
regex = re.compile("[a-z]{2}[0-9]{4}[0-9a-z]*")                    # 1
while True:                                                        # 0.5
    # input the Tax Code
    earthquake_id = input("Enter the Earthquake ID or q to quit: ")  # 0.5
    if earthquake_id == "q":                                       # 0.5
        break
    # compare the regex to the string
    match = re.fullmatch(regex, earthquake_id)                     # 1
    # check it there's a match
    if match:  # match object not None                             # 0.5
        print("Valid Earthquake ID")                               # 0.5
    else:                                                          # 0.5
        print("Not a valid Earthquake ID")                         # 0.5
```

### Question 4.b

**[7 Marks]**

The file `earthquakes.log` contains information on earthquakes recorded over a 30-day period in 2023. Each line of the file contains the following:

```text
Time-stamp␣Magnitude␣Earthquake ID␣Location
e.g.  2023-05-09T05:50:48.940Z␣1.759␣hv73393612␣Hawaii
```

The magnitude is a decimal number, with one or more digits to the right of the decimal point. The character ␣ indicates a space separating the components on the line.

Write a Python program which uses a regular expression and a dictionary to determine and display the Earthquake ID with the highest magnitude, and the corresponding magnitude, as follows:

- Create an empty dictionary to store each Earthquake ID and the associated magnitude
- Open the `earthquakes.log` file
- For each line of the file:
  - Use a single regular expression to find the Magnitude and the Earthquake ID in the line, and capture both of these values separately.
  - Insert the Earthquake ID and the Magnitude into the dictionary.
- Determine and display the Earthquake ID with the highest Magnitude, and the associated Magnitude.

> [!NOTE]
> In the module's `earthquakes.log` that example line is `2023-05-09T05:50:48.940Z 1.75999999 hv73393612 Hawaii`.

### Answer 4.b

```python
import re                                                                  # 0.5
earthquakes = {}                                                           # 0.5
# compile the regex
regex = re.compile("(\d(?:\.\d*)?) ([a-z]{2}[0-9]{4}[0-9a-z]*)")           # 1
# Open the file
with open("earthquakes.log") as earthquakes_file:                          # 0.5
    # for each line of the file
    for line in earthquakes_file:                                          # 0.5
        # Use a regular expression to search for the earthquake id and the magnitude,
        # and capture each of them separately.
        result = re.search(regex, line)                                    # 1
        earthquakes[result.group(2)] = float(result.group(1))              # 1
    # Determine and display the earthquake id with the highest amount of tax paid.
    max_earthquake_id = max(earthquakes, key=earthquakes.get)
    print("Earthquake ID with the highest magnitude:", max_earthquake_id,
          "with Magnitude", earthquakes[max_earthquake_id])
```

> [!NOTE]
> It gives the paper's answer, us7000jvl3 at 7.1. But `\d` before the point allows a single digit only, so a magnitude of 10 would match as 0. There's no `if result:` either, so any line without a match crashes the program with `AttributeError`. The comments still mention "Tax Code" and "tax paid" from another paper.

### Question 4.c

**[7 Marks]**

The Locations in the `earthquakes.log` file can contain letters (uppercase and lowercase), spaces and hyphens, e.g. Xinjiang-Xizang border region

Write a Python program which uses a regular expression and a dictionary to determine and display the Location associated with the highest number of earthquakes in the file, and the corresponding number:

- Open the `earthquakes.log` file
- Read in the entire contents of the file
- Use a regular expression to find every Location in the contents and capture them; this returns a list of the Locations.
- Determine the frequency of each Location in the list and assign the Location and its frequency to a dictionary.
- Display the Location associated with the highest frequency, and the corresponding frequency.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter the Earthquake ID or q to quit: ak0235spcjeq
Valid Earthquake ID
Enter the Earthquake ID or q to quit: ci40220079
Valid Earthquake ID
Enter the Earthquake ID or q to quit: usd000jl9q
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: k0235so11nd
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: ci402
Not a valid Earthquake ID
Enter the Earthquake ID or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Earthquake ID with the highest magnitude: us7000jvl3 with Magnitude 7.1
```

Fig 4-3: Sample Output from Part (c)

```text
Location with most earthquakes: Alaska with 3272 earthquakes
```

### Answer 4.c

```python
import re                                                          # 0.5
# Create an empty dictionary to store the locations and their frequencies
frequencies = {}                                                   # 0.5
# Open the file
with open("earthquakes.log") as earthquakes_file:                  # 0.5
    # read in the entire contents of the file
    contents = earthquakes_file.read()                             # 0.5
    # Use a regular expression to find every tax category and capture it
    locations_list = re.findall(r"[a-z]{2}[0-9]{4}[0-9a-z]* ([a-zA-Z-\s]+)", contents)  # 2.5
# for each location in the list
for location in locations_list:                                    # 0.5
    location = location.strip()
    # update the location's frequency in the dictionary
    frequencies[location] = frequencies.get(location, 0) + 1       # 1
# display the location with the highest frequency
max_location = max(frequencies, key=frequencies.get)
print("Location with most earthquakes:", max_location, "with",
      frequencies[max_location], "earthquakes")
```

> [!NOTE]
> Gives the paper's answer (Alaska, 3272, from all 8264 lines). `\s` also matches the newline, which is why `.strip()` is needed. `([A-Za-z -]+?)[ \t]*$` with `re.MULTILINE` keeps each match on its own line.

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods and `shelve`, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
