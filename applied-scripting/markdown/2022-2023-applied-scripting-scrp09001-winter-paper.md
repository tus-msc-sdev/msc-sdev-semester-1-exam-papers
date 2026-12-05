# SCRP09001 Applied Scripting Languages: Winter Examinations 2022/2023

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09001-29426_2022_2023_Exam][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                        |                    |                     |
| **Created** | Nov 6, 2023 - 10:26:04                          |                    |                     |
|             |                                                 |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2022-2023-applied-scripting-scrp09001-winter-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2022-2023-applied-scripting-scrp09001-winter-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2022/2023**

|                  |                                                                    |
|------------------|--------------------------------------------------------------------|
| **Module**       | SCRP09001-29426 - Applied Scripting Languages                      |
| **Examiners**    | Mr. Cormac Mac Giolla Éain (Internal), Dr. Nadia Kanwal (External) |
| **Time allowed** | 2 Hours                                                            |
| **Instructions** | Answer 3 questions. All questions carry equal marks.               |

> [!NOTE]
> Worked answers: [the official solutions](2022-2023-applied-scripting-scrp09001-winter-solution.md), with corrections, and tested code in [../python/2022-2023-applied-scripting-scrp09001-winter-solution.py](../python/2022-2023-applied-scripting-scrp09001-winter-solution.py).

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

### Question 1.b

**[5 Marks]**

Write a Python program which repeatedly inputs usernames and validates them using the function from part (a), until the user chooses to quit.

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

### Question 2.b

**[14 Marks]**

Use a loop to implement each round of voting as follows:

- display the round number and the number of candidates
- display the names of the candidates in alphabetical order and for each candidate, input the number of votes they received and update the corresponding dictionary value
- determine and display the total number of votes received by all candidates in the current round
- determine and display the name of each candidate, the number of votes received and the percentage of the total, in order of votes received, highest to lowest
- if the leading candidate has received more than 50% of the votes, break from the loop; otherwise remove the candidate with the least number of votes from the dictionary and add them to a list of eliminated candidates

### Question 2.c

**[2 Marks]**

Display the results of the election, including:

- The name of the winning candidate
- The names of the eliminated candidates, along with the round number in which they were eliminated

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

### Question 3.b

**[2 Marks]**

Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Question 3.c

**[2 Marks]**

Create one or more data structures (lists and/or dictionaries) to store the data from the file. The program will need to create visualisations based on:

- The age values and the charges values (lists)
- The frequencies of the smokers values, i.e. the number of smokers and non-smokers (dictionary)
- The frequencies of the region values, i.e. how many in each region (dictionary)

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

- A histogram of the customer's ages, using appropriate bins (intervals);
- A box plot of the charges incurred by each customer, including the median and mean lines;
- A bar chart of the number of smokers and non-smokers;
- A pie chart of the percentage frequency of each region, along with the percentage values.

Figure 3-2: Sample Output from Question 3

![Figure 3-2: Sample output from Question 3](images/scrp09001-29426-2022-2023-exam-m-d928527/p05-1.png)

## Question 4

**[Total Marks: 20]**

### Question 4.a

**[6 Marks]**

Aircraft are uniquely identified by a Tail Number. In the United States, the Tail Number consists of the letter N followed by one to five digits, followed by zero to four uppercase letters, e.g. `N12345AB`.

Write a program which repeatedly inputs values and uses Python's `re` (regular expression) module to determine and display whether or not it is a valid Tail Number.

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

## Appendices

Pages 7-12 of the paper are the module's reference appendices "for Python version 3.8": string methods and functions, the `string` module, `random`, list/dict methods, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
