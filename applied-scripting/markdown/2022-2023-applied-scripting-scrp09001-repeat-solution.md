# SCRP09001 Applied Scripting Languages: Autumn (Repeat) Examinations 2022/2023: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09001-29426_2022_2023_Repeat_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                    |                    |                     |
| **Created** | Nov 1, 2022 - 16:22:57                                      |                    |                     |
|             |                                                             |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2022-2023-applied-scripting-scrp09001-repeat-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2022-2023-applied-scripting-scrp09001-repeat-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py](../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py).
> The paper on its own: [176-scrp09001-29426-2022-2023-repeat-exam](2022-2023-applied-scripting-scrp09001-repeat-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored, with the marking scheme kept as comments. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py](../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py), run against the module's own `titanic.csv` and `taxes.txt`.

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Autumn/Repeat Examinations 2022/2023**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09001-29426 - Applied Scripting Languages        |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[10 Marks]**

A web site specifies the following criteria for passwords:

- must be between 8 and 15 characters in length (inclusive)
- includes at least one of each the following:
  - uppercase letters
  - lowercase letters
  - digits
  - special (non-alphanumeric) characters.

Write a Python function which takes a single string parameter representing a password and then returns a boolean value indicating whether or not the password is valid. Include a suitable documentation string for this function.

### Answer 1.a

```python
def is_valid_password(password):                                # 1 mark
    """
    Validate password based on the following criteria           # 2 marks
    - must be between 8 and 15 characters in length (inclusive)
    - includes at least one of each the following:
        uppercase letters
        lowercase letters
        digits
        special (non-alphanumeric) characters.

    Parameters
    ----------
    password : string                                           # 1 mark
        The password to be validated.

    Returns
    -------
    bool                                                        # 1 mark
        True if the password is valid, False otherwise.
    """
    # check for incorrect length
    if not 8 <= len(password) <= 15:                            # 1 mark
        return False                                            # ½ mark
    else:  # check for required characters
        # initialise flag variables                             # 1 mark
        lowercase = False
        uppercase = False
        digit = False
        special = False
        # check each character in the password                  # 1 mark
        for character in password:
            if character.islower():                             # ½ mark each test
                lowercase = True
            elif character.isupper():
                uppercase = True
            elif character.isdigit():
                digit = True
            elif not character.isalnum():
                special = True
        # check if all flags are True                           # 1 mark
        if lowercase and uppercase and digit and special:
            return True
        else:
            return False
```

### Question 1.b

**[5 Marks]**

Write a Python program which repeatedly inputs passwords and validates them using the function from part (a), until the user chooses to quit.

### Answer 1.b

```python
if __name__ == "__main__":                                      # ½ mark
    while True:                                                 # ½ mark
        password = input("Enter a password or q to quit: ")     # ½ mark
        if password == "q":                                     # ½ mark
            break                                               # ½ mark
        else:                                                   # ½ mark
            if is_valid_password(password):                     # ½ mark
                print("Password is valid")                      # ½ mark
            else:                                               # ½ mark
                print("Password is not valid")                  # ½ mark
```

### Question 1.c

**[5 Marks]**

In a separate file, write PyTest unit tests for the function in part (a), as follows:

| Password         | Valid? |
|------------------|--------|
| &Now4Something   | Y      |
| 4Ever!           | N      |
| 2Good2Be4Gotten? | N      |
| Secret123        | N      |
| OpenSesame!      | N      |
| open_sesame123   | N      |

### Answer 1.c

```python
from asl_2022_23_repeat_q1_function_is_valid_password import is_valid_password   # 1 mark

def test_is_valid_password():                                   # 1 mark (must start with test_)
    assert is_valid_password("&Now4Something") == True          # ½ mark each
    assert is_valid_password("4Ever!") == False
    assert is_valid_password("2Good2Be4Gotten?") == False
    assert is_valid_password("Secret123") == False
    assert is_valid_password("OpenSesame!") == False
    assert is_valid_password("open_sesame123") == False
```

> [!NOTE]
> All six cases pass. The failing ones each break one rule: too short, 16 characters, no special character, no digit, no uppercase letter.

## Question 2

**[Total Marks: 20]**

The Two-Round System is a voting method used to elect a single candidate, where voters cast a single vote for their preferred candidate. The election proceeds to a second round only if in the first round no candidate has received more than 50% of votes cast.

Write a Python program which uses a dictionary to process the results of such an election.

### Question 2.a

**[3 Marks]**

Initialise the dictionary as follows:

- Create an empty dictionary which will store the name of each candidate (as key) and the number of votes received (as value).
- Use a loop to input the name of each candidate, until the user indicates they are finished. For each name entered, the candidate should be inserted into the dictionary as a key with a value of zero, unless the candidate already exists in the dictionary, in which case a suitable message should be displayed.

### Answer 2.a

```python
# Initialise
# create empty dictionary
results = {}                                                    # ½ mark
# input names
while True:                                                     # ½ mark
    candidate = input("Enter candidate's name or q to continue: ")  # ½ mark
    if candidate == "q":                                        # ½ mark
        break
    elif candidate in results:                                  # ½ mark
        print("Candidate already included")
    else:
        # insert candidate into dictionary
        results[candidate] = 0                                  # ½ mark
```

### Question 2.b

**[2 Marks]**

Use a loop to enter the number of votes for each candidate:

- display the names of the candidates in alphabetical order
- input the number of votes received by each candidate and update the dictionary value

### Answer 2.b

```python
# enter results
for candidate in sorted(results):
    results[candidate] = int(input("Enter number of votes for " + candidate + ": "))
```

### Question 2.c

**[5 Marks]**

Determine and display the following:

- The number of candidates
- The total number of votes received by all candidates
- In order of votes received, highest to lowest: the name of each candidate, the number of votes received and the percentage of the total

### Answer 2.c

```python
# display results - 5 marks
print("\nNumber of Candidates:", len(results))                  # 1 mark
total_votes = sum(results.values())
print("Total Votes:", total_votes)                              # 1 mark
for candidate in sorted(results, key=results.get, reverse=True):              # 1.5 marks
    print(f"{candidate}: {results.get(candidate)} ({results.get(candidate)/total_votes:.1%})")  # 1.5 marks
```

### Question 2.d

**[10 Marks]**

Determine and display the name of the winning candidate, as follows:

- If the candidate with the most votes has received more than 50% of the total, then display their name as the winner;
- Otherwise, input votes for the two highest candidates and display the name of the candidate with the most votes in this second round of voting.

### Answer 2.d

```python
# Determine the winner
# candidate with most votes
leader = max(results, key=results.get)
print("Candidate with most votes", leader)                      # 1 mark
# check for winner
if results[leader]/total_votes > 0.5:
    print("Winner:", leader)                                    # 1 mark
# otherwise need a run-off:
else:                                                           # ½ mark
    # create a new dictionary for the run-off
    results2 = {}                                               # ½ mark
    # remove leader from dictionary
    del results[leader]
    # add to new dictionary
    results2[leader] = 0                                        # 1 mark
    # get runner-up
    runner_up = max(results, key=results.get)
    # add to new dictionary
    results2[runner_up] = 0                                     # 1 mark
    print("\nRun-off")
    # enter results - 2 marks
    for candidate in sorted(results2):
        results2[candidate] = int(input("Enter number of votes for " + candidate + ": "))
    # display results - 2 marks
    for candidate in sorted(results2, key=results2.get, reverse=True):
        print(f"{candidate}:{results2.get(candidate)} ({results2.get(candidate)/total_votes:.1%})")
    winner = max(results2, key=results2.get)
    print("Winner", winner)                                     # 1 mark
```

> [!NOTE]
> **Correction:** the run-off percentages divide by the *first* round's `total_votes`, so they don't add up to 100%. Use `sum(results2.values())` for the second round. The tested version shares one `show_results()` function between the two rounds.

## Question 3

**[Total Marks: 20]**

The file `titanic.csv` is a comma-separated-values file containing information on passengers on the Titanic. Here is an excerpt:

Figure 3-1: Excerpt of the titanic.csv file

| age | fare   | pclass | survived |
|-----|--------|--------|----------|
| 29  | 211.34 | 1      | yes      |
| 1   | 151.55 | 1      | yes      |
| 2   | 151.55 | 1      | no       |

It contains 4 columns, as follows:

| Column   | Meaning                                                            |
|----------|--------------------------------------------------------------------|
| age      | The passenger's age                                                |
| fare     | The price paid for the passenger's ticket                          |
| pclass   | The passenger class, 1 (1st Class), 2 (2nd Class) or 3 (3rd Class) |
| survived | Whether or not the passenger survived                              |

Write a Python program to visualise the data, as follows:

### Question 3.a

**[1 Mark]**

Import `matplotlib.pyplot` as `plt`. You may not import any other libraries, modules or features.

### Answer 3.a

```python
import matplotlib.pyplot as plt
```

### Question 3.b

**[2 Marks]**

Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Answer 3.b

```python
try:                                                            # ½ mark each
    with open("titanic.csv") as datafile:
        ...  # parts (c) to (f) go here
except FileNotFoundError:
    print("Unable to open the file titanic.csv")
```

### Question 3.c

**[2 Marks]**

Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on:

- The age values and the fares values (lists)
- The frequencies of the survived values, i.e. the number who survived/didn't survive (dictionary)
- The frequencies of the pclass values, i.e. how many in each passenger class (dictionary)

### Answer 3.c

```python
ages_list = []                                                  # ½ mark each
fares_list = []
survived_dict = {}
pclass_dict = {}
```

### Question 3.d

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 4 components and assign to 4 variables; use exception handling to deal with the situation where the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; use exception handling to deal with the situation where a value is not in the correct format to convert.

### Answer 3.d

```python
headings = datafile.readline()                                  # ½ mark
for line in datafile:                                           # ½ mark
    try:                                    # 1 mark, including split and exception
        age, fare, pclass, survived = line.strip().split(",")
        try:                                                    # 1 mark
            ages_list.append(int(age))
        except ValueError:
            print("Unable to convert age value:", age)
        try:                                                    # 1 mark
            fares_list.append(float(fare))
        except ValueError:
            print("Unable to convert fare value:", fare)
        survived_dict[survived] = survived_dict.get(survived, 0) + 1   # 1 mark
        pclass_dict[pclass] = pclass_dict.get(pclass, 0) + 1
    except ValueError:
        print("Incorrect format for line:", line)
```

> [!NOTE]
> Right for this file: 263 passengers have a blank age and one has a blank fare, and each is skipped without losing the rest of the line. It prints 264 "Unable to convert" messages, though.

### Question 3.e

**[2 Marks]**

Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 4 plots in a 2 x 2 grid, with dimensions 12" x 12", and set a suitable title for the figure.

### Answer 3.e

```python
fig, ax = plt.subplots(2, 2, figsize=(12, 12))
fig.suptitle("Visualisation of Titanic Passenger Data")
```

### Question 3.f

**[8 Marks]**

Create the following visualisations, with appropriate titles and labels and display them in the same figure:

- A histogram of the passenger's ages, using appropriate bins (intervals);
- A box plot of the fares associated with each ticket, including the median and mean lines;
- A bar chart of the number of passengers who survived and didn't survive;
- A pie chart of the percentage frequency of each passenger class, along with the percentage values.

Figure 3-2: Sample Output from Question 3

![Figure 3-2: Sample output from Question 3](images/scrp09001-29426-2022-2023-repeat-exam-m-d928527/p05-1.png)

> [!NOTE]
> In the module's `titanic.csv`, 263 of the 1,309 passengers have no age and one has no fare. That's what the conversion exception handling in 3(d) is for: skip the missing value, keep the rest of the line.

### Answer 3.f

```python
# Histogram - 2 marks
ax[0,0].set_title("Histogram of Passenger Ages")
ax[0,0].set_xlabel("Age")
ax[0,0].set_ylabel("Number of Passengers")
bins = range(0, max(ages_list)+10, 10)
ax[0,0].set_xticks(bins)
ax[0,0].hist(ages_list, bins, ec="black")

# Box Plot - 1.5 marks
ax[0,1].set_title("Box Plot of Ticket Fares")
ax[0,1].set_ylabel("Ticket Fare (£)")
ax[0,1].boxplot(fares_list, showmeans=True, meanline=True)

# Bar chart - 3 marks
ax[1,0].set_title("Bar Chart of Survival")
ax[1,0].set_xlabel("Number of Passengers")
ax[1,0].set_ylabel("Survived")
ypos = (0, 1)                                   # Set the y position for the bars
ax[1,0].set_yticks(ypos)                        # set the y ticks
ax[1,0].set_yticklabels(survived_dict.keys())   # Set the y-labels
ax[1,0].barh(ypos, survived_dict.values())      # Draw the bar chart

# Pie chart - 1.5 marks
ax[1,1].set_title("Pie Chart of Passenger Class")
ax[1,1].pie(pclass_dict.values(), labels=pclass_dict.keys(), autopct="%.0f%%")
```

> [!NOTE]
> Matches Figure 3-2. With the module's file: 500 survived, 809 didn't; classes 1: 323, 2: 277, 3: 709. Finish with `plt.show()` to display it.

## Question 4

**[Total Marks: 20]**

### Question 4.a

**[6 Marks]**

A country assigns each citizen a unique Tax Code. Each Tax Code consists of two uppercase letters followed by six digits, followed by a single letter, e.g. `AB123456C`.

Write a Python program which repeatedly inputs values and uses Python's `re` (regular expression) module to determine and display whether or not it is a valid Tax Code.

### Answer 4.a

```python
import re                                                       # 0.5
# compile the regex
regex = re.compile("[A-Z]{2}[0-9]{6}[A-Z]")                     # 1
while True:                                                     # 0.5
    # input the Tax Code
    tax_code = input("Enter the Tax Code or q to quit: ")       # 0.5
    if tax_code == "q":                                         # 0.5
        break
    # compare the regex to the string
    match = re.fullmatch(regex, tax_code)                       # 1
    # check if there's a match
    if match:  # match object not None                          # 0.5
        print("Valid Tax Code")                                 # 0.5
    else:                                                       # 0.5
        print("Not a valid Tax Code")                           # 0.5
```

### Question 4.b

**[7 Marks]**

The file `taxes.txt` contains information on citizens. Each line contains the following:

```text
Name␣Tax Code␣Tax Category␣Tax Paid
e.g.  Charles Francis Xavier␣WT257544D␣2␣2631.33
```

The Tax Categories are 1A, 1B, 2, 3 or 4, and Tax Paid is a decimal number with two decimal places.

Write a Python program which determines the citizen with the highest amount of tax paid and displays their Tax Code:

- Create an empty dictionary to store the Tax Codes and Tax Paid amounts
- Compile a regular expression to search a string for a Tax Code, Tax Category and Tax Paid, and capture the Tax Code and Tax Paid
- Open the file
- For each line of the file:
  - Apply the regular expression to the current line.
  - Insert the Tax Code and the Tax Paid into the dictionary.
- Determine and display the Tax Code with the highest amount of Tax Paid.

### Answer 4.b

```python
import re                                                       # 0.5
tax_codes = {}                                                  # 0.5
# compile the regex
regex = re.compile("([A-Z]{2}[0-9]{6}[A-Z]) [1-4][AB]? (\d+.\d{2})")   # 1
# Open the file
with open("taxes.txt") as taxes_file:                           # 0.5
    # for each line of the file
    for line in taxes_file:                                     # 0.5
        # Use a regular expression to search for the tax_code and the tax paid,
        # and capture each of them separately.
        result = re.search(regex, line)                         # 1
        tax_codes[result.group(1)] = float(result.group(2))     # 1
    # Determine and display the tax code with the highest amount of tax paid.
    print("Tax code with the highest amount of Tax Paid:", max(tax_codes, key=tax_codes.get))  # 1
```

### Question 4.c

**[7 Marks]**

Write a Python program which determines and displays the Tax Category with the highest number of citizens, as follows:

- Create an empty dictionary to store the Tax Categories and their frequencies
- Open the file
- Read in the entire contents of the file as a string
- Use a regular expression to find each Tax Category and capture it; this returns a list of the Tax Categories in the file.
- For each Tax Category in the list, update the Tax Category's frequency in the dictionary
- Display the Category associated with the highest frequency.

> [!NOTE]
> Five lines of the module's `taxes.txt` have only one decimal place (e.g. `Johnny Blaze JC018600X 2 4720.3`), so a pattern that insists on two misses them. The answers are `AP090219U` (9964.22) for 4(b) and category `2` (15 of 57 citizens) for 4(c).

### Answer 4.c

```python
import re                                                       # 0.5
# Create an empty dictionary to store the tax_categories and their frequencies
frequencies = {}                                                # 0.5
# Open the file
with open("taxes.txt") as taxes_file:                           # 0.5
    # read in the entire contents of the file
    contents = taxes_file.read()                                # 0.5
    # Use a regular expression to find every tax category and capture it
    tax_category_list = re.findall(r"[A-Z]{2}[0-9]{6}[A-Z] ([1-4][AB]?) \d+.\d{2}", contents)  # 2.5
# for each tax_category in the list
for tax_category in tax_category_list:                          # 0.5
    # update the tax_category's frequency in the dictionary
    frequencies[tax_category] = frequencies.get(tax_category, 0) + 1   # 1
# display the tax_category with the highest frequency
print("tax_category with highest frequency:", max(frequencies, key=frequencies.get))  # 1
```

> [!NOTE]
> Both give the right answers with the module's `taxes.txt`, but partly by luck: `AP090219U` (9964.22) and category `2` (15 of 57).
>
> - `.` in `\d+.\d{2}` matches *any* character, not just a decimal point. Five lines have one decimal place, like `4720.3`; this pattern still matches them, but captures `4720` instead of `4720.3`. Escape the dot (`\.`), and allow one or two decimals (`\d+\.\d{1,2}`), since the file doesn't keep to the paper's two.
> - `[1-4][AB]?` also accepts categories that don't exist, like `3B`. `(1A|1B|2|3|4)` is exact.
> - In 4(b) there's no `if result:`, so a line without a match crashes. Write the pattern as a raw string.

## Appendices

Pages 7-12 of the paper are the module's reference appendices "for Python version 3.8": string methods and functions, the `string` module, `random`, list/dict methods, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
