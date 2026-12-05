# SCRP09005 Applied Scripting: Autumn (Repeat) Examinations 2023/2024

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_2023_2024_Repeat_Exam][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                               |                    |                     |
| **Created** | Sep 5, 2024 - 10:51:35                                 |                    |                     |
|             |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2023-2024-applied-scripting-scrp09005-repeat-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2023-2024-applied-scripting-scrp09005-repeat-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Autumn (Repeat) Examinations 2023/2024**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37758 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2023-2024-applied-scripting-scrp09005-repeat-solution.md), with corrections, and tested code in [../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py](../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py).

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[10 Marks]**

Email addresses for Staff in TUS Athlone take the following formats:

| Format | Pattern                                                                         | Example           |
|--------|---------------------------------------------------------------------------------|-------------------|
| New    | firstname.lastname@tus.ie                                                       | sam.bloggs@tus.ie |
| Old    | flastname@ait.ie (the first initial of the first name followed by the lastname) | sbloggs@ait.ie    |

**1.** Write a Python function which generates a staff email address. The function should take two parameters:

- A string parameter representing a person's full name, in the format "Firstname␣Lastname".
- An optional boolean parameter indicating whether or not the email address should use the new format; this should default to `True` (meaning the new format).

The function should return a string representing the email address. Include a suitable documentation string for this function.

**2.** Staff members' full names take the format "Firstname␣Lastname" but some staff have lastnames that contain spaces, e.g. "Mac␣Giolla␣Eain". In such cases, any spaces should be replaced with hyphens - i.e. "Mac-Giolla-Eain".

Write a Python function which takes a single string parameter representing a full name and then returns the full name with spaces in the lastname replaced by hyphens. Include a suitable documentation string for this function.

### Question 1.b

**[4 Marks]**

Write a Python program which repeatedly prompts for fullname and email format, and uses the functions from part (a) to generate the corresponding email address, until the user chooses to quit.

### Question 1.c

**[6 Marks]**

For Part (c) you may only import the pytest module and the functions from Part (a).

**1.** Write PyTest unit tests for the function in Part (a)(i), with the following inputs:

| Full Name  | New Format               |
|------------|--------------------------|
| Sam Bloggs | True                     |
| Sam Bloggs | False                    |
| Sam Bloggs | (parameter not provided) |

**2.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs:

| Full Name             |
|-----------------------|
| Sam Bloggs            |
| Sam Mac Bloggs        |
| Sam Mac Giolla Bloggs |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

**Sample Output**

Fig 1: Sample Output from Part 1(b)

```text
Enter the name in the format firstname lastname: Sam Bloggs
Use new email format, y/n? y
Email address is: sam.bloggs@tus.ie
Create another, y/n? y
Enter the name in the format firstname lastname: Sam Bloggs
Use new email format, y/n? n
Email address is: sbloggs@ait.ie
Create another, y/n? n
```

## Question 2

**[Total Marks: 20]**

Write a Python program which manages annual subscriptions using the `datetime` and `shelve` modules, as follows:

### Question 2.a

**[3 Marks]**

**1.** Import the `datetime` and `shelve` modules. You may not import anything else.

**2.** Use a context manager to open a shelve file. The shelve file will use a service name as the key and a date object corresponding the original subscription date as the value.

**3.** Use a repeating menu to provide the following choices: Add, Remove, Display, Clear and Quit.

### Question 2.b

**[4 Marks]**

Provide code to process the Add choice:

- Input the service name
- If the service already exists in the shelve file, then display a suitable message;
- Otherwise input the original subscription date in the format dd/mm/yyyy, convert it to a date object and insert the name and date into the shelve file, and display a suitable message.

### Question 2.c

**[2 Marks]**

Provide code to process the Remove choice:

- Input the service name
- If the service does not exist in the shelve file, then display a suitable message;
- Otherwise remove the service from the shelve file, and display a suitable message.

### Question 2.d

**[9 Marks]**

Provide code to process the Display choice:

- If there are no entries in the shelve file, then display a suitable message;
- Otherwise display the details of the service in the shelve file, in alphabetical order by name:
  - The service name
  - The service's next renewal date
  - The number of days until the next renewal date
  - The number of years subscribed at the next renewal date

### Question 2.e

**[1 Mark]**

Provide code to process the Clear choice, which involves deleting the contents of the shelve file, and display a suitable message.

### Question 2.f

**[1 Mark]**

Provide code to process the Quit choice, which involves exiting the repeating menu loop, and display a suitable message.

**Sample Output**

Fig 2-1: Sample Output from Question 2

```text
[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the service's name: TV Licence
Enter the original subscription date in the form dd/mm/YYYY: 30/4/2005
Added TV Licence with Date 30/4/2005

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the service's name: TV Licence
The service already exists in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the service's name: Broadband
Enter the original subscription date in the form dd/mm/YYYY: 10/11/2012
Added Broadband with Date 10/11/2012

[A]dd [R]emove [D]isplay [C]lear [Q]uit: a
Enter the service's name: zCloud
Enter the original subscription date in the form dd/mm/YYYY: 1/6/2020
Added zCloud with Date 1/6/2020

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next Renewal    Days until renewal     Years subscribed
Broadband  10/11/2023            183                    11
TV Licence 30/04/2024            355                    19
zCloud     01/06/2023             21                     3

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the service's name: pMail
The name does not exist in the system

[A]dd [R]emove [D]isplay [C]lear [Q]uit: r
Enter the service's name: Broadband
Removed Broadband

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
Name      Next Renewal    Days until renewal     Years subscribed
TV Licence 30/04/2024            355                    19
zCloud     01/06/2023             21                     3

[A]dd [R]emove [D]isplay [C]lear [Q]uit: c
Deleted all entries

[A]dd [R]emove [D]isplay [C]lear [Q]uit: d
No subscriptions available

[A]dd [R]emove [D]isplay [C]lear [Q]uit: q
Goodbye
```

## Question 3

**[Total Marks: 20]**

The file `hosting_data.csv` is a comma-separated-values file containing data on the hosting performance of Fortune 100 company websites. Here is an excerpt:

Figure 3-1: Excerpt of the hosting_data.csv file

| Company                 | OS                  | DNS   | Connect | Total |
|-------------------------|---------------------|-------|---------|-------|
| Aetna                   | Linux               | 0.673 | 0.001   | 0.674 |
| Alcoa                   | unknown             | 0.34  | 0.132   | 0.472 |
| American Electric Power | Windows Server 2008 | 0.327 | 0.19    | 0.517 |
| American Express        | Linux               | 0.583 | 0.009   | 0.592 |
| American Intl. Group    | unknown             | 0.286 | 0.014   | 0.3   |

It contains 5 columns, as follows:

| Column  | Meaning                                                             |
|---------|---------------------------------------------------------------------|
| Company | The name of the company                                             |
| OS      | The Operating System used by the server hosting the company website |
| DNS     | The time taken for the DNS lookup of the hostname                   |
| Connect | The time taken to connect to the server                             |
| Total   | The total time (DNS time + Connect time)                            |

Write a Python program to visualise the data, as follows:

### Question 3.a

**[2 Marks]**

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other modules or features.

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Question 3.b

**[2 Marks]**

Create one or more data structures to store the data from the file. The program will need to create visualisations based on:

- The frequencies of the OS values, i.e. how many companies are associated with each OS (dictionary)
- The DNS values, the Connect values and the Total values (lists)

### Question 3.c

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 5 components and assign to 5 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; (you may assume that all values are in the correct format for converting).

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 4 plots in 2 rows and 2 columns, with dimensions 20" x 20".

**2.** Display a suitable title for the overall figure.

### Question 3.e

**[9 Marks]**

Create the following visualisations, with appropriate titles and labels and display them in the same figure:

- A histogram of the Total values, using appropriate bins (intervals)
- A box plot of the Total values, showing the mean line
- A scatter plot of the Connect values versus the DNS values.
- A pie chart of the percentage frequency of each Operating System, showing the percentages.

Fig 3-2: Sample Output from Part 3(e)

![Fig 3-2: Sample output from Part 3(e)](images/scrp09005-37758-2023-2024-repeat-exam-m-d928527/p07-1.png)

> [!NOTE]
> In the module's `hosting_data.csv`, Aetna's Connect time is `#0.001`, so it doesn't convert, whatever the paper says. Plan for it.

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

In Debian Linux, a username must start with a lowercase letter, and can only be followed by lowercase letters, digits, underscore characters `_` and/or hyphens `-`.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Debian Linux username.

### Question 4.b

**[7 Marks]**

The file `quota_exceeded.log` contains information on users who have exceeded the user data storage quota. Each line of the file contains the following:

```text
Name␣Username␣Amount Exceeded␣Faculty
e.g.  Rita la Cantaora␣rital␣704␣Engineering & Informatics
```

Write a Python program which uses a regular expression and a dictionary to determine the user with the highest amount exceeded and display their Username:

- Create an empty dictionary to store each username and the associated amount exceeded
- Open the `quota_exceeded.log` file
- For each line of the file:
  - Use a single regular expression to find the Username and the Amount Exceeded in the line, and capture both of these values separately.
  - Insert the Username and the Amount Exceeded into the dictionary.
- Determine and display the Username with the highest Amount Exceeded.

### Question 4.c

**[7 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the Faculty associated with the highest number of users in the file:

- Open the `quota_exceeded.log` file
- Read in the entire contents of the file
- Use a regular expression to find every Faculty in the contents and capture them; this returns a list of the Faculties.
- Determine the frequency of each Faculty in the list and assign the Faculty and its frequency to a dictionary.
- Display the Faculty associated with the highest frequency.

> [!NOTE]
> The module's data file is called `exceeded_quota.log`, not `quota_exceeded.log`.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter a username or q to quit: jbloggs
Valid Username
Enter a username or q to quit: j-bloggs_123
Valid Username
Enter a username or q to quit: JBloggs
Not a valid Username
Enter a username or q to quit: 3bloggs
Not a valid Username
Enter a username or q to quit: jblogg$
Not a valid Username
Enter a username or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Username with highest amount exceeded: tadhga
```

Fig 4-3: Sample Output from Part (c)

```text
Faculty with most users over the quota: Science & Health
```

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods and `shelve`, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
