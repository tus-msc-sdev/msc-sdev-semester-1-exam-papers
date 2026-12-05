# SCRP09001 Applied Scripting Languages: Winter Examinations 2022/2023: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09001-29426_2022_2023_Exam_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-----------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                  |                    |                     |
| **Created** | Nov 1, 2022 - 16:28:00                                    |                    |                     |
|             |                                                           |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2022-2023-applied-scripting-scrp09001-winter-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2022-2023-applied-scripting-scrp09001-winter-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2022-2023-applied-scripting-scrp09001-winter-solution.py](../python/2022-2023-applied-scripting-scrp09001-winter-solution.py).
> The paper on its own: [175-scrp09001-29426-2022-2023-exam](2022-2023-applied-scripting-scrp09001-winter-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored, with the marking scheme kept as comments. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2022-2023-applied-scripting-scrp09001-winter-solution.py](../python/2022-2023-applied-scripting-scrp09001-winter-solution.py), run against the module's own `insurance.csv` and `flights.txt`.

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2022/2023**

|                  |                                                                    |
|------------------|--------------------------------------------------------------------|
| **Module**       | SCRP09001-29426 - Applied Scripting Languages                      |
| **Examiners**    | Mr. Cormac Mac Giolla Éain (Internal), Dr. Nadia Kanwal (External) |
| **Time allowed** | 2 Hours                                                            |
| **Instructions** | Answer 3 questions. All questions carry equal marks.               |

---

## Question 1

**[Total Marks: 20]**

> [!IMPORTANT]
> You may not import any libraries, modules or features for this question.

### Question 1.a

**[10 Marks]**

A web site specifies the following criteria for usernames:

- cannot contain the text `Admin`
- cannot be longer than 15 characters
- contains only letters, digits and/or underscores.

**1.** Write a Python function which takes a single string parameter representing a username and then returns a boolean value indicating whether or not the username is valid based on the above criteria.

**2.** Include a suitable documentation string for this function.

### Answer 1.a

```python
def is_valid_username(username):                                # 1 mark
    """
    Validate a username based on the criteria:                  # 2 marks
        - cannot contain the text Admin
        - cannot be longer than 15 characters
        - contains only letters, digits and/or underscores.

    Parameters
    ----------
    username : string                                           # 1 mark
        The username to be validated.

    Returns
    -------
    bool                                                        # 1 mark
        True if the username is valid, False otherwise.
    """
    # Check if the username contains Admin or if username is too long
    if "Admin" in username or len(username) > 15:               # 1 mark
        return False                                            # ½ mark
    else:                                                       # ½ mark
        # Check if it contains an invalid character
        for character in username:                              # ½ mark
            # if the character is invalid
            if not character.isalpha() and not character.isdigit() and character != '_':  # 1 mark
                return False                                    # ½ mark
        # reached end of for loop
        else:                                                   # ½ mark
            return True                                         # ½ mark
```

### Question 1.b

**[5 Marks]**

Write a Python program which repeatedly inputs usernames and validates them using the function from part (a), until the user chooses to quit.

### Answer 1.b

```python
if __name__ == "__main__":                                      # ½ mark
    while True:                                                 # ½ mark
        username = input("Enter a username or q to quit: ")     # ½ mark
        if username == "q":                                     # ½ mark
            break                                               # ½ mark
        else:                                                   # ½ mark
            if is_valid_username(username):                     # ½ mark
                print("Username is valid")                      # ½ mark
            else:                                               # ½ mark
                print("Username is not valid")                  # ½ mark
```

### Question 1.c

**[5 Marks]**

In a separate file, write PyTest unit tests for the function in part (a), as follows:

| Username                            | Valid? |
|-------------------------------------|--------|
| jbloggs                             | Yes    |
| Bloggs2022                          | Yes    |
| Joe_Bloggs1990                      | Yes    |
| MyAdmin                             | No     |
| Oscar_Fingal_OFlahertie_Wills_Wilde | No     |
| Grace_O'Malley                      | No     |

### Answer 1.c

```python
from asl_2022_23_q1_function_validate_username import is_valid_username   # 1 mark

def test_validate_username():                                   # 1 mark (must start with test_)
    assert is_valid_username("jbloggs") == True                 # ½ mark each
    assert is_valid_username("Bloggs2022") == True
    assert is_valid_username("Joe_Bloggs1990") == True
    assert is_valid_username("MyAdmin") == False
    assert is_valid_username("Oscar_Fingal_OFlahertie_Wills_Wilde") == False
    assert is_valid_username("Grace_O'Malley") == False
```

> [!NOTE]
> All six cases pass. `assert is_valid_username(...)` and `assert not is_valid_username(...)` are the more usual style than `== True` / `== False`.

## Question 2

**[Total Marks: 20]**

The Exhaustive Ballot is a voting system used to elect a single winner, where voters cast a single vote for their preferred candidate. If no candidate has received more than 50% of votes cast, then the candidate with the fewest votes is eliminated and a further round of voting occurs. This process is repeated for as many rounds as necessary until one candidate has a majority.

Write a Python program which uses a dictionary to process the results of such an election.

> [!IMPORTANT]
> You may only import the `sys` module for this question. You may not import any other libraries, modules or features.

### Question 2.a

**[4 Marks]**

Initialise the dictionary as follows:

- Create an empty dictionary which will store the name of each candidate (as key) and the number of votes received (as value).
- Use a loop to input the name of each candidate, until the user indicates they are finished. For each name entered, the candidate should be inserted into the dictionary as a key with a value of zero, unless the candidate already exists in the dictionary, in which case a suitable message should be displayed.
- After the loop, check if the dictionary is empty, in which case a suitable message should be displayed and the program terminated using `sys.exit()`.

### Answer 2.a

```python
# initialisation
import sys                                                      # ½ mark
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
if len(results) == 0:                                           # ½ mark
    print("No candidates entered, quitting")
    sys.exit()
```

### Question 2.b

**[14 Marks]**

Use a loop to implement each round of voting as follows:

- display the round number and the number of candidates
- display the names of the candidates in alphabetical order and for each candidate, input the number of votes they received and update the corresponding dictionary value
- determine and display the total number of votes received by all candidates in the current round
- determine and display the name of each candidate, the number of votes received and the percentage of the total, in order of votes received, highest to lowest
- if the leading candidate has received more than 50% of the votes, break from the loop; otherwise remove the candidate with the least number of votes from the dictionary and add them to a list of eliminated candidates

### Answer 2.b

```python
# Voting: keep going until there's a winner (>50% of the votes)
round = 1                                                       # ½ mark
eliminated = []  # candidates who have been eliminated          # ½ mark
while True:                                                     # ½ mark
    print("\nRound:", round)                                    # ½ mark
    # enter results - 2 marks
    for candidate in sorted(results):
        results[candidate] = int(input("Enter number of votes for " + candidate + ": "))
    # display results - 5 marks
    print("Number of Candidates:", len(results))                # 1 mark
    total_votes = sum(results.values())
    print("Total Votes:", total_votes)                          # 1 mark
    for candidate in sorted(results, key=results.get, reverse=True):          # 1.5 marks
        print(f"{candidate}: {results.get(candidate)} ({results.get(candidate)/total_votes:.1%})")  # 1.5 marks
    # Determine the candidate with most votes
    leader = max(results, key=results.get)                      # ½ mark
    print("Candidate with most votes:", leader)                 # ½ mark
    # check for winner
    if results[leader]/total_votes > 0.5:                       # ½ mark
        break                                                   # ½ mark
    # otherwise remove the candidate with the least votes
    else:                                                       # ½ mark
        loser = min(results, key=results.get)                   # ½ mark
        print("Eliminating candidate with least votes:", loser) # ½ mark
        # delete from the dictionary
        del results[loser]                                      # ½ mark
        # add to list of eliminated candidates
        eliminated.append(loser)                                # ½ mark
        # increase round
        round += 1                                              # ½ mark
```

### Question 2.c

**[2 Marks]**

Display the results of the election, including:

- The name of the winning candidate
- The names of the eliminated candidates, along with the round number in which they were eliminated

### Answer 2.c

```python
# Final Results
print("\nWinner:", leader)                                      # ½ mark
if len(eliminated) > 0:                                         # ½ mark
    print("Eliminated Candidates")
    print("Round Candidate")
    for round in range(0, len(eliminated)):                     # ½ mark
        print(f"{round+1:3} {eliminated[round]}")               # ½ mark
```

> [!NOTE]
> It works: one candidate goes per round, so a candidate's position in `eliminated` plus one is the round they went out in.
>
> - `round` hides Python's built-in `round()` function. Call it `round_number`.
> - The paper asks for the number of candidates to be shown *with* the round number, before the votes are entered. This prints it after.
> - A round with no votes at all crashes on the division by `total_votes`.

## Question 3

**[Total Marks: 20]**

The file `insurance.csv` is a comma-separated-values file containing information on Health Insurance customers. Here is an excerpt:

Figure 3-1: Excerpt of insurance.csv

| age | smoker | region    | charges   |
|-----|--------|-----------|-----------|
| 19  | yes    | southwest | 16884.924 |
| 18  | no     | southeast | 1725.5523 |
| 28  | no     | southeast | 4449.462  |

It contains 4 columns, as follows:

| Column  | Meaning                                     |
|---------|---------------------------------------------|
| age     | The customer's age                          |
| smoker  | Whether or not the customer is a smoker     |
| region  | The region where the customer lives         |
| charges | The health charges incurred by the customer |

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
    with open("insurance.csv") as datafile:
        ...  # parts (c) to (f) go here
except FileNotFoundError:
    print("Unable to open the file insurance.csv")
```

### Question 3.c

**[2 Marks]**

Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on:

- The age values and the charges values (lists)
- The frequencies of the smokers values, i.e. the number of smokers and non-smokers (dictionary)
- The frequencies of the region values, i.e. how many in each region (dictionary)

### Answer 3.c

```python
ages_list = []                                                  # ½ mark each
charges_list = []
smokers_dict = {}
regions_dict = {}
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
        age, smoker, region, charges = line.strip().split(",")
        try:                                                    # 1 mark
            ages_list.append(int(age))
        except ValueError:
            print("Unable to convert age value:", age)
        try:                                                    # 1 mark
            charges_list.append(float(charges))
        except ValueError:
            print("Unable to convert charges value:", charges)
        smokers_dict[smoker] = smokers_dict.get(smoker, 0) + 1  # 1 mark
        regions_dict[region] = regions_dict.get(region, 0) + 1
    except ValueError:
        print("Incorrect format for line:", line)
```

### Question 3.e

**[2 Marks]**

Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 4 plots in a 2 x 2 grid, with dimensions 12" x 12", and set a suitable title for the figure.

### Answer 3.e

```python
fig, ax = plt.subplots(2, 2, figsize=(10, 10))
fig.suptitle("Visualisation of Insurance Customer Data")
```

> [!NOTE]
> **Correction:** the paper asks for 12" x 12", so `figsize=(12, 12)`.

### Question 3.f

**[8 Marks]**

Create the following visualisations, with appropriate titles and labels and display them in the same figure:

- A histogram of the customer's ages, using appropriate bins (intervals);
- A box plot of the charges incurred by each customer, including the median and mean lines;
- A bar chart of the number of smokers and non-smokers;
- A pie chart of the percentage frequency of each region, along with the percentage values.

Figure 3-2: Sample Output from Question 3

![Figure 3-2: Sample output from Question 3](images/scrp09001-29426-2022-2023-exam-m-d928527/p05-1.png)

### Answer 3.f

```python
# Histogram - 2 marks
ax[0,0].set_title("Histogram of Customer Ages")
ax[0,0].set_xlabel("Age")
ax[0,0].set_ylabel("Number of Customers")
bins = range(0, max(ages_list)+10, 10)
ax[0,0].set_xticks(bins)
ax[0,0].hist(ages_list, bins, ec="black")

# Box Plot - 1.5 marks
ax[0,1].set_title("Box Plot of Charges")
ax[0,1].set_ylabel("Charges ($)")
ax[0,1].boxplot(charges_list, showmeans=True, meanline=True)

# Bar chart - 3 marks
ax[1,0].set_title("Bar Chart of Smokers/Non-Smokers")
ax[1,0].set_xlabel("Number of Customers")
ypos = (0, 1)                                   # Set the y position for the bars
ax[1,0].set_yticks(ypos)                        # set the y ticks
ax[1,0].set_yticklabels(smokers_dict.keys())    # Set the y-labels
ax[1,0].barh(ypos, smokers_dict.values())       # Draw the bar chart

# Pie chart - 1.5 marks
ax[1,1].set_title("Pie Chart of Regions")
ax[1,1].pie(regions_dict.values(), labels=regions_dict.keys(), autopct="%.0f%%")
```

> [!NOTE]
> - The paper asks you to *display* the figure, so finish with `plt.show()`.
> - `ypos = (0, 1)` only works with exactly two smoker values. `ax[1,0].barh(list(smokers_dict.keys()), list(smokers_dict.values()))` does the same job for any number.
> - The box plot draws the median line on its own; `showmeans=True, meanline=True` adds the mean as a dashed line.
>
> With the module's `insurance.csv` (1,338 customers): 274 smokers, 1,064 non-smokers; regions southeast 364, southwest 325, northwest 325, northeast 324.

## Question 4

**[Total Marks: 20]**

### Question 4.a

**[6 Marks]**

Aircraft are uniquely identified by a Tail Number. In the United States, the Tail Number consists of the letter N followed by one to five digits, followed by zero to four uppercase letters, e.g. `N12345AB`.

Write a program which repeatedly inputs values and uses Python's `re` (regular expression) module to determine and display whether or not it is a valid Tail Number.

### Answer 4.a

```python
import re                                                       # 0.5
# compile the regex
regex = re.compile("N[0-9]{1,5}[A-Z]{0,4}")                     # 1
while True:                                                     # 0.5
    # input the Tail Number
    tail_num = input("Enter the Tail Number or q to quit: ")    # 0.5
    if tail_num == "q":                                         # 0.5
        break
    # compare the regex to the string
    match = re.fullmatch(regex, tail_num)                       # 1
    # check if there's a match
    if match:  # match object not None                          # 0.5
        print("Valid Tail Number")                              # 0.5
    else:                                                       # 0.5
        print("Not a valid Tail Number")                        # 0.5
```

### Question 4.b

**[7 Marks]**

The file `flights.txt` contains information on US flights. Each line contains the following:

```text
Airline Code␣Tail Number␣Destination Code␣Distance travelled in miles
e.g.  WN␣N754␣PHX␣1999
```

Destination codes consist of three uppercase letters, and distances are integers.

Write a Python program which determines the flight with the highest distance travelled and displays the Tail Number as follows:

- Create an empty dictionary to store the Tail Numbers and distances
- Compile a regular expression to search a string for a Tail Number, Destination Code and distance, and capture the Tail Number and distance
- Open the file
- For each line of the file:
  - Apply the regular expression to the current line.
  - Insert the Tail Number and the distance into the dictionary.
- Determine and display the Tail Number with the greatest distance.

### Answer 4.b

```python
import re                                                       # 0.5
aircraft = {}                                                   # 0.5
# compile the regex
regex = re.compile("(N[0-9]{1,5}[A-Z]{0,4}) [A-Z]{3} (\d+)")    # 1
# Open the file
with open("flights.txt") as flights_file:                       # 0.5
    # for each line of the file
    for line in flights_file:                                   # 0.5
        # Use a regular expression to search for the tail number and the distance,
        # and capture each of them separately.
        result = re.search(regex, line)                         # 1
        aircraft[result.group(1)] = float(result.group(2))      # 1
    # Determine and display the aircraft with the greatest distance.
    print("Aircraft with Greatest Distance:", max(aircraft, key=aircraft.get))  # 1
```

### Question 4.c

**[7 Marks]**

Airlines are identified by a two-letter code, e.g. `WN`. Write a Python program which determines and displays the Airline code associated with the highest number of flights in the `flights.txt` file, as follows:

- Create an empty dictionary to store the Airline Codes and their frequencies
- Open the file
- Read in the entire contents of the file as a string
- Use a regular expression to find every Airline Code and capture it; this returns a list of the Airline Codes.
- For each Airline Code in the list, update the Airline Code's frequency in the dictionary
- Display the Airline Code associated with the highest frequency.

> [!TIP]
> With the module's `flights.txt` (194 flights), the answers are `N3AEAA` (2689 miles) for 4(b) and `WN` (32 flights) for 4(c).

### Answer 4.c

```python
import re                                                       # 0.5
# Create an empty dictionary to store the airlines and their frequencies
frequencies = {}                                                # 0.5
# Open the file
with open("flights.txt") as flights_file:                       # 0.5
    # read in the entire contents of the file
    contents = flights_file.read()                              # 0.5
    # Use a regular expression to find every airline and capture it
    airline_list = re.findall(r"([A-Z]{2}) N[0-9]{1,5}[A-Z]{0,4}", contents)  # 2.5
# for each airline in the list
for airline in airline_list:                                    # 0.5
    # update the airline's frequency in the dictionary
    frequencies[airline] = frequencies.get(airline, 0) + 1      # 1
# display the airline with the highest frequency
print("Airline with most flights:", max(frequencies, key=frequencies.get))  # 1
```

> [!NOTE]
> Both give the right answers with the module's `flights.txt`: `N3AEAA` (2689 miles) and `WN` (32 of 194 flights).
>
> - In 4(b) there's no `if result:`, so a line without a match crashes. The paper says distances are integers, so `int()` rather than `float()`.
> - Write the 4(b) pattern as a raw string (`r"(N..."`): `"\d"` in a normal string is a deprecated escape.
> - In 4(c), `[A-Z]{2}` misses airline codes with a digit, like `B6` (JetBlue). There are none in this file, but `^([A-Z0-9]{2}) ` with `re.MULTILINE` is safer, and anchoring to the start of the line stops it matching inside other text.

## Appendices

Pages 7-12 of the paper are the module's reference appendices "for Python version 3.8": string methods and functions, the `string` module, `random`, list/dict methods, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
