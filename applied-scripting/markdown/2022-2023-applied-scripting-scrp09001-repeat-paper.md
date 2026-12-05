# SCRP09001 Applied Scripting Languages: Autumn (Repeat) Examinations 2022/2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09001-29426_2022_2023_Repeat_Exam][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                               |                    |                     |
| **Created** | Jun 19, 2023 - 16:24:39                                |                    |                     |
|             |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2022-2023-applied-scripting-scrp09001-repeat-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2022-2023-applied-scripting-scrp09001-repeat-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Autumn/Repeat Examinations 2022/2023**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09001-29426 - Applied Scripting Languages        |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2022-2023-applied-scripting-scrp09001-repeat-solution.md), with corrections, and tested code in [../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py](../python/2022-2023-applied-scripting-scrp09001-repeat-solution.py).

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

### Question 1.b

**[5 Marks]**

Write a Python program which repeatedly inputs passwords and validates them using the function from part (a), until the user chooses to quit.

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

## Question 2

**[Total Marks: 20]**

The Two-Round System is a voting method used to elect a single candidate, where voters cast a single vote for their preferred candidate. The election proceeds to a second round only if in the first round no candidate has received more than 50% of votes cast.

Write a Python program which uses a dictionary to process the results of such an election.

### Question 2.a

**[3 Marks]**

Initialise the dictionary as follows:

- Create an empty dictionary which will store the name of each candidate (as key) and the number of votes received (as value).
- Use a loop to input the name of each candidate, until the user indicates they are finished. For each name entered, the candidate should be inserted into the dictionary as a key with a value of zero, unless the candidate already exists in the dictionary, in which case a suitable message should be displayed.

### Question 2.b

**[2 Marks]**

Use a loop to enter the number of votes for each candidate:

- display the names of the candidates in alphabetical order
- input the number of votes received by each candidate and update the dictionary value

### Question 2.c

**[5 Marks]**

Determine and display the following:

- The number of candidates
- The total number of votes received by all candidates
- In order of votes received, highest to lowest: the name of each candidate, the number of votes received and the percentage of the total

### Question 2.d

**[10 Marks]**

Determine and display the name of the winning candidate, as follows:

- If the candidate with the most votes has received more than 50% of the total, then display their name as the winner;
- Otherwise, input votes for the two highest candidates and display the name of the candidate with the most votes in this second round of voting.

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

### Question 3.b

**[2 Marks]**

Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Question 3.c

**[2 Marks]**

Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on:

- The age values and the fares values (lists)
- The frequencies of the survived values, i.e. the number who survived/didn't survive (dictionary)
- The frequencies of the pclass values, i.e. how many in each passenger class (dictionary)

### Question 3.d

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 4 components and assign to 4 variables; use exception handling to deal with the situation where the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; use exception handling to deal with the situation where a value is not in the correct format to convert.

### Question 3.e

**[2 Marks]**

Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 4 plots in a 2 x 2 grid, with dimensions 12" x 12", and set a suitable title for the figure.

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

## Question 4

**[Total Marks: 20]**

### Question 4.a

**[6 Marks]**

A country assigns each citizen a unique Tax Code. Each Tax Code consists of two uppercase letters followed by six digits, followed by a single letter, e.g. `AB123456C`.

Write a Python program which repeatedly inputs values and uses Python's `re` (regular expression) module to determine and display whether or not it is a valid Tax Code.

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

## Appendices

Pages 7-12 of the paper are the module's reference appendices "for Python version 3.8": string methods and functions, the `string` module, `random`, list/dict methods, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
