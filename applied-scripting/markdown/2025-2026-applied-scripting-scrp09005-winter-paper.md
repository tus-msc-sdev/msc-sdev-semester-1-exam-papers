# SCRP09005 Applied Scripting: Winter Examinations 2025/2026

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_EXAM_Winter_2025_2026][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                               |                    |                     |
| **Created** | Apr 15, 2026 - 11:56:40                                |                    |                     |
|             |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2025-2026-applied-scripting-scrp09005-winter-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2025-2026-applied-scripting-scrp09005-winter-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2025/2026**

|                   |                                                                                                                                                                                                                                                                                                             |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Module**        | SCRP09005-37758 - Applied Scripting                                                                                                                                                                                                                                                                         |
| **Programmes**    | AL_KSAIM_9, AL_KAIMF_9 - MSc in Software Design with Artificial Intelligence; AL_KCNCM_9, AL_KCNCF_9 - MSc in Software Design with Cloud Native Computing; AL_KSDIM_9JN - MSc in Software Design with Digitalisation; AL_KSDIP_9JN - Postgraduate Diploma in Science in Software Design with Digitalisation |
| **Year of study** | 1, 2                                                                                                                                                                                                                                                                                                        |
| **Examiners**     | Cormac Mac Giolla Éain (Internal), Dr. Nadia Kanwal (External)                                                                                                                                                                                                                                              |
| **Time allowed**  | 2 Hours                                                                                                                                                                                                                                                                                                     |
| **Instructions**  | Answer 3 questions. All questions carry equal marks.                                                                                                                                                                                                                                                        |

The use of programmable or text storing calculators is expressly forbidden. Where a candidate answers more than the required number of questions, the examiner will mark all questions attempted and then select the highest scoring ones. There are no additional requirements for this paper.

> [!NOTE]
> Worked answers: [the official solutions](2025-2026-applied-scripting-scrp09005-winter-solution.md), with corrections, and tested code in [../python/2025-2026-applied-scripting-scrp09005-winter-solution.py](../python/2025-2026-applied-scripting-scrp09005-winter-solution.py).

---

## Question 1

**[Total Marks: 20]**

For this Question, you may assume pytest and your own user-defined functions from Parts (a)(ii) and (b)(i) have been imported as required. You may not import anything else.

### Question 1.a

**[15 Marks]**

An International Standard Serial Number (ISSN) is an eight-digit code to uniquely identify a periodical publication, such as a magazine. An ISSN consists of 7 digits followed by a check character, which is either a digit or the letter 'X' (representing 10).

The integrity of an ISSN can be verified using its check digit. This is done by multiplying each of the first 7 digits by a factor of 8 to 2 corresponding to their position from left to right. The results are added together and the total is divided by 11. The remainder modulo 11 is then subtracted from 11 to get the check character. If the result is 10, the check character is 'X'. If the result is 11, the check character is '0'. (See Figure 1 for a worked example.)

**1.** Write a Python function which takes a single string parameter representing the first seven digits of an ISSN and returns a string representing the calculated check character. Include a suitable NumPy-style documentation string for this function, containing an `Examples` section which includes doctests for the following test cases:

| Input       | Expected Output |
|-------------|-----------------|
| `"0378595"` | `'5'`           |
| `"0028086"` | `'0'`           |
| `"2434561"` | `'X'`           |

**2.** Write a Python function which takes a single string parameter representing an ISSN and returns a boolean value indicating whether or not it is a valid ISSN, according to the above definition.

**3.** Write PyTest unit test functions for the function in Part (a)(ii) for the following test cases:

| Description               | Input         | Expected Output |
|---------------------------|---------------|-----------------|
| Valid                     | `"03785955"`  | `True`          |
| Incorrect check character | `"13785955"`  | `False`         |
| Too few characters        | `"0378595"`   | `False`         |
| Too many characters       | `"037859555"` | `False`         |
| Invalid character "A"     | `"A3785955"`  | `False`         |

### Question 1.b

**[5 Marks]**

**1.** Write a Python function which takes two parameters, the first representing the exchange rate from Euros to Pounds (Sterling), and an optional parameter representing an amount in Euros (default value is 1). The function should calculate and return the equivalent amount in Pounds.

**2.** Write PyTest unit test functions for the function in Part (b)(i) for the following test cases:

| Description         | Exchange Rate | Euro Amount | Expected Output |
|---------------------|---------------|-------------|-----------------|
| Default Euro amount | 1             |             | 1               |
| Decimal result      | 0.87          | 0.1         | 0.087           |

**Fig 1: Example of the ISSN Check Character Calculation** - valid ISSN `"2434561X"`


| Value | Position | Weighting           | Result     |
|-------|----------|---------------------|------------|
| 2     | 1        | 8                   | 2 * 8 = 16 |
| 4     | 2        | 7                   | 4 * 7 = 28 |
| 3     | 3        | 6                   | 3 * 6 = 18 |
| 4     | 4        | 5                   | 4 * 5 = 20 |
| 5     | 5        | 4                   | 5 * 4 = 20 |
| 6     | 6        | 3                   | 6 * 3 = 18 |
| 1     | 8        | 2                   | 1 * 1 = 2  |
|       |          | **Total**           | 122        |
|       |          | **Mod 11**          | 1          |
|       |          | **Take from 11**    | 10         |
|       |          | **Check character** | 'X'        |

> [!NOTE]
> The last row is as printed: it should read position 7 and 1 * 2 = 2.

## Question 2

**[Total Marks: 20]**

For this question, you may assume that the following have been imported: `random.shuffle()`, `random.choice()`, and `time.perf_counter()`. You may not import anything else.

Secret Santa is a gift-giving tradition in which each member of a group is randomly allocated another member to give a gift to. For example, if the group contains Ashok, Bláthnaid, Carla and Dawid, one possible allocation could be: Ashok gives to Carla, Bláthnaid gives to Ashok, Carla gives to Dawid and Dawid gives to Bláthnaid.

### Question 2.a

**[4 Marks]**

Write a Python function which takes a list of names as parameter and returns a dictionary representing the Secret Santa allocation using the following approach:

```text
Shuffle the list of names
Create an empty dictionary
For each index and name in the list except the last
    Insert the current name as a key in the dictionary with the name at the next index as its value
Insert the last name of the list as a key with the first name of the list as its value
Return the dictionary
```

### Question 2.b

**[8 Marks]**

**1.** Write a Python function `is_valid_allocation()` that takes a dictionary representing a Secret Santa allocation and returns `True` if no person is allocated to themselves, `False` otherwise.

**2.** Write a function which takes a list of names as parameter and returns a dictionary representing the Secret Santa allocation using the following approach:

```text
Repeat indefinitely
    Copy the list of names and shuffle it to create a list of recipients
    Create an empty dictionary
    For each giver and recipient in the original list and shuffled list:
        Insert the giver as a key and the recipient as its value in the dictionary
    If this is a valid allocation
        Return the dictionary
```

### Question 2.c

**[5 Marks]**

Write a Python function which takes a list of names as parameter and returns a dictionary representing the Secret Santa allocation using the following approach:

```text
Repeat indefinitely
    Create an empty dictionary
    For each giver in the list of givers
        Create a copy of the givers list as receivers
        Remove the giver from the receivers
        Remove from receivers anyone already assigned as a receiver
        If the list of receivers is empty, break from for loop
        Otherwise, pick a random receiver from the list and
            insert the giver and receiver as key-value pair into the dictionary
    If all givers were successfully assigned, return the dictionary
```

### Question 2.d

**[3 Marks]**

Write a function that takes a Secret Santa allocation function, a list of names, and an optional number of repetitions as parameters (default value is 1000). The function should run the allocation function the specified number of times and return the total time taken to complete.

**Example**

Fig 2.1: Example of names list

| Index | Type | Size | Value     |
|-------|------|------|-----------|
| 0     | str  | 5    | Ashok     |
| 1     | str  | 9    | Bláthnaid |
| 2     | str  | 5    | Carla     |
| 3     | str  | 5    | Dawid     |

Fig 2.2: Example of secret_santa allocation dictionary

| Key       | Type | Size | Value     |
|-----------|------|------|-----------|
| Ashok     | str  | 5    | Dawid     |
| Bláthnaid | str  | 5    | Carla     |
| Carla     | str  | 5    | Ashok     |
| Dawid     | str  | 9    | Bláthnaid |

Fig 2.3: Example of timing results

```text
Enter the names, separated by spaces: Ashok Bláthnaid Carla Dawid
time_allocation_function(allocate_receivers1,names,reps=1000)=0.00385
time_allocation_function(allocate_receivers2,names,reps=1000)=0.00393
time_allocation_function(allocate_receivers3,names,reps=1000)=0.00254
```

## Question 3

**[Total Marks: 20]**

The file `bike_rentals.csv` is a comma-separated values file containing information on daily bike rentals over a 12 month period. The following is an extract:

Fig 3.1: Excerpt of the file bike_rentals.csv

| Season | Month | Day       | Temp | Rentals |
|--------|-------|-----------|------|---------|
| Winter | 1     | Saturday  | 8.2  | 985     |
| Winter | 1     | Sunday    | 9.1  | 801     |
| Winter | 1     | Monday    | 1.2  | 1349    |
| Winter | 1     | Tuesday   | 1.4  | 1562    |
| Winter | 1     | Wednesday | 2.7  | 1600    |

The column headings are explained in Figure 3.2.

Write a Python program to visualise the data, as follows. You may assume that `matplotlib.pyplot` has been imported as `plt`. You may not import anything else.

### Question 3.a

**[3 Marks]**

**1.** Open the `bike_rentals.csv` file for reading; use exception handling to deal with the situation where the file cannot be found.

**2.** Create the following data structures:

- Dictionaries to store the total number of rentals per Season, Month and Day.
- Dictionaries to store the frequencies of the values in Day column.
- Lists to store the values of the Temp and Rentals columns.

Figure 3.3 provides a table showing sample data for the data structures.

### Question 3.b

**[5 Marks]**

**1.** Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 5 components and assign to 5 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting and calculating as required; (you may assume that all numeric values are in the correct format for converting).

**2.** Calculate the average rental per day of the week and store the results in a dictionary.

### Question 3.c

**[12 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 6 visualisations in 3 rows and 2 columns, with dimensions 13" x 15".

**2.** Display a suitable title for the overall figure.

**3.** Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A pie chart showing the total rentals for each season, displaying the percentage on each segment.
- A bar chart showing the average bike rentals for each day of the week.
- A scatter plot of the bike rentals versus temperature.
- A box plot of the daily bike rentals, showing the mean.
- A histogram of the daily bike rentals, using appropriate bins (intervals).
- A line plot of total bike rentals per month.

Figure 3-4 provides an example of the figure containing all six visualisations.

Fig 3-2: Explanations of the Column Headings

| Column  | Meaning                                                                               |
|---------|---------------------------------------------------------------------------------------|
| Season  | The season in which the rentals occurred, e.g. Winter, Spring, Summer, Autumn.        |
| Month   | The month number associated with the rental, from 1 to 12.                            |
| Day     | The day of the week on which the rental occurred, e.g. Saturday, Sunday, Monday, etc. |
| Temp    | The temperature in degrees Celsius on the day of the rental.                          |
| Rentals | The total number of bikes rented on that day.                                         |

Fig 3-3: Sample data in the data structures

| Name           | Type | Size | Value                                                                        |
|----------------|------|------|------------------------------------------------------------------------------|
| day_avg        | dict | 7    | `{'Saturday':4550.542857142857, 'Sunday':4228.828571428571, 'Monday':43 ...` |
| day_counts     | dict | 7    | `{'Saturday':105, 'Sunday':105, 'Monday':105, 'Tuesday':104, 'Wednesday ...` |
| day_totals     | dict | 7    | `{'Saturday':477807, 'Sunday':444027, 'Monday':455503, 'Tuesday':469109 ...` |
| monthly_totals | dict | 12   | `{'1':134933, '2':151352, '3':228920, '4':269094, '5':331686, '6':34634 ...` |
| season_totals  | dict | 4    | `{'Winter':471348, 'Spring':918589, 'Summer':1061129, 'Autumn':841613}`      |
| rentals_list   | list | 731  | `[985, 801, 1349, 1562, 1600, 1606, 1510, 959, 822, 1321, ...]`              |
| temps_list     | list | 731  | `[8.2, 9.1, 1.2, 1.4, 2.7, 1.6, 1.2, -0.2, -1.5, -0.9, ...]`                 |

Fig 3-4: Sample Output from Part 3(c)

![Fig 3-4: Sample output from Part 3(c)](images/scrp09005-37758-exam-winter-2025-2026-m-d928527/p07-1.png)

## Question 4

**[Total Marks: 20]**

For this question, you may assume that the `re` module has been imported. You may not import anything else.

### Question 4.a

**[6 Marks]**

The Canadian Service Number is a personal identification code that has evolved over time as follows:

| Period     | Format                              | Pattern   |
|------------|-------------------------------------|-----------|
| Up to 1960 | one letter followed by five digits  | LDDDDD    |
| 1960-1990  | nine digits                         | DDDDDDDDD |
| Since 1990 | one letter followed by eight digits | LDDDDDDDD |

where L represents any single uppercase letter (A-Z) and D represents any single digit (0-9).

Write a Python program which inputs a string and then determines and displays a message indicating which version of the Canadian Service Number it corresponds to, or "Not valid" if the input does not match any of the formats above.

### Question 4.b

**[8 Marks]**

The file `payroll.txt` contains salary information on Canadian service personnel. Each line of the file contains the following:

```text
Name␣Service Number␣Salary␣Province
e.g. Marie Tremblay␣J50958705␣71038.39␣Newfoundland and Labrador
```

where the Service Number can be in any one of the formats described in Part (a). The character ␣ indicates a space separating the components on the line. See Figure 4.2 for an excerpt of the file.

Write a Python program which uses a regular expression and a dictionary to determine the user with the highest salary and display their Service Number, as follows:

- Create an empty dictionary to store each Service Number and its associated Salary
- Open the file `payroll.txt`
- For each line of the file:
  - Use a single regular expression to search for the Service Number and the Salary in the line, and, if both exist on the line, capture both of these values separately.
  - Insert the Service Number and the Salary into the dictionary as a key-value pair.
- Determine and display the Service Number with the highest Salary, along with their salary.

### Question 4.c

**[6 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the Province associated with the highest number of Service personnel in the `payroll.txt` file, as follows:

- Open the `payroll.txt` file
- Read in the entire contents of the file into a single string
- Use a regular expression to find every Province in the contents and capture them; this returns a list of the Provinces.
- Determine the frequency of each Province in the list and store the Province and its frequency in a dictionary as a key-value pair.
- Display the Province with the highest frequency, and the corresponding frequency.

Fig 4.1: Sample Outputs from Part (a)

```text
Enter a Service Number: W14315
Up to 1960

Enter a Service Number: 429880183
1960-1990

Enter a Service Number: J50958705
Since 1990s

Enter a Service Number: CK5095870
Not valid
```

Fig 4.2: Excerpt from file payroll.txt

```text
Marie Tremblay J50958705 71038.39 Newfoundland and Labrador
Taylor MacDonald W14315 73022.04 Ontario
Pat O'Reilly X82505 69425.97 Alberta
Raven Littlebird D44644 69254.44 British Columbia
Noah Clearwater J04305258 75468.47 Saskatchewan
Alex Leblanc 429880183 66385.9 Quebec
Chris Martin Y88864 65426.74 Prince Edward Island
Jean Tremblay 931503390 73260.29 Nova Scotia
Dakota Sky 302486561 73189.64 Saskatchewan
```

Fig 4.3: Output from Part (b)

```text
Service Number with highest salary: J04305258
Salary: 75468.47
```

Fig 4.4: Output from Part (c)

```text
Province with most Service personnel: Newfoundland and Labrador
Number of personnel: 8
```

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices:

| Appendix  | Contents                                                                                                                                    |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| I(a)-(c)  | Python string methods, string functions, and the `string` module's variables                                                                |
| II(a)-(c) | The `random` module, list/dict methods and `shelve`, and the `datetime` module                                                              |
| III       | Matplotlib (`plt.subplots`, `fig.suptitle`, `ax.bar`/`barh`/`boxplot`/`hist`/`pie`/`plot`/`scatter`/`violinplot`, titles, labels and ticks) |
| IV(a)-(b) | Regular expression syntax, and the `re` module's functions and flags                                                                        |

The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
