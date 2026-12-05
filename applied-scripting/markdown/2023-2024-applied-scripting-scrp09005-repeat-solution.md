# SCRP09005 Applied Scripting: Autumn (Repeat) Examinations 2023/2024: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_2023_2024_Repeat_Solutions][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                    |                    |                     |
| **Created** | Nov 3, 2023 - 12:51:06                                      |                    |                     |
|             |                                                             |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2023-2024-applied-scripting-scrp09005-repeat-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2023-2024-applied-scripting-scrp09005-repeat-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py](../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py).
> The paper on its own: [180-scrp09005-37758-2023-2024-repeat-exam](2023-2024-applied-scripting-scrp09005-repeat-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored. Where it doesn't run, gives the wrong answer or answers a different question, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py](../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py). They reproduce the paper's sample outputs from the module's own `hosting_data.csv` and `exceeded_quota.log`.

> [!WARNING]
> The official Question 2 here is the *birthdays* program, which is the Winter 2023/24 paper's Question 2. This paper's *subscriptions* program was printed in the [Winter 2023/24 solutions](2023-2024-applied-scripting-scrp09005-winter-solution.md#answer-2a): the two papers' Question 2 answers were swapped.

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Autumn (Repeat) Examinations 2023/2024**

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

### Answer 1.a

```python
def mk_email_address(fullname, new_format=True):
    """
    Generate an AIT/TUS staff email address

    Parameters
    ----------
    fullname : str
        The person's fullname in the format firstname lastname.
    new_format : bool, optional
        Whether or not the email address should use the new format.
        The default is True.

    Returns
    -------
    email_address : str
        The email address based on the fullname.
    """
    firstname, lastname = fullname.lower().split()
    if new_format:
        email_address = firstname + "." + lastname + "@tus.ie"
    else:
        email_address = firstname[0] + lastname + "@ait.ie"
    return email_address

def prepare_fullname(fullname):
    """
    Convert any spaces in the lastname to hyphens

    Parameters
    ----------
    fullname : str
        A person's name in the format firstname lastname, where lastname
        can contain spaces.

    Returns
    -------
    str
        The fullname with spaces in the lastname replaced with hyphens.
    """
    firstname, lastname = fullname.split(maxsplit=1)
    lastname = lastname.replace(" ", "-")
    return firstname + " " + lastname
```

> [!NOTE]
> `fullname.lower().split()` raises `ValueError` for a name with a space in the lastname. That's fine when the name goes through `prepare_fullname()` first, as in Part (b), but `split(maxsplit=1)` is safer.

### Question 1.b

**[4 Marks]**

Write a Python program which repeatedly prompts for fullname and email format, and uses the functions from part (a) to generate the corresponding email address, until the user chooses to quit.

### Answer 1.b

```python
if __name__ == "__main__":
    while True:
        fullname = input("Enter the name in the format firstname lastname: ")
        response = input("Use new email format, y/n? ")
        if response == "y":
            email_format = True
        else:
            email_format = False
        print("Email address is:", mk_email_address(prepare_fullname(fullname), email_format))
        choice = input("Create another, y/n? ")
        if choice != "y":
            break
```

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

### Answer 1.c

```python
from q1_mk_email_address import mk_email_address, prepare_fullname
import pytest

def test_mk_email_address():
    assert mk_email_address("Sam Bloggs", True) == "sam.bloggs@tus.ie"
    assert mk_email_address("Sam Bloggs", False) == "sbloggs@ait.ie"
    assert mk_email_address("Sam Bloggs") == "sam.bloggs@tus.ie"

def test_prepare_fullname():
    assert prepare_fullname("Sam Bloggs") == "Sam Bloggs"
    assert prepare_fullname("Sam Mac Bloggs") == "Sam Mac-Bloggs"
    assert prepare_fullname("Sam Mac Giolla Bloggs") == "Sam Mac-Giolla-Bloggs"

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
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

## Answer 2

As printed, this is the birthdays program (see the warning above).

```python
import datetime
import shelve

with shelve.open("birthdays") as birthdays:
    while True:
        choice = input("[A]dd [E]dit [R]emove [D]isplay [C]lear [Q]uit: ")
        # Q 2(b)
        if choice.lower()[0] == "a":
            name = input("Enter the person's name: ")
            if name in birthdays:
                print("The name already exists in the system")
                continue
            dob_string = input("Enter the date of birth in the form dd/mm/YYYY: ")
            # Convert the date of birth into a date object
            dob_obj = datetime.datetime.strptime(dob_string, "%d/%m/%Y")
            # insert the details into the dictionary
            birthdays[name] = dob_obj
            print("Added", name, "with Date of Birth", dob_string)
        # Q 2(c)
        elif choice.lower()[0] == "r":
            name = input("Enter the person's name: ")
            if name not in birthdays:
                print("The name does not exist in the system")
                continue
            del birthdays[name]
            print("Removed", name)
        # Q 2(d)
        elif choice.lower()[0] == "d":
            if birthdays:
                # Get today, and from that get the current year
                today = datetime.date.today()
                this_year = today.year
                print("Name   Next birthday   Days until birthday   Age next birthday")
                # Determine each person's next birthday, given their date of birth
                for name in sorted(birthdays):
                    dob_obj = birthdays[name]
                    # Create a date object for the birthday this year
                    birthday = datetime.date(this_year, dob_obj.month, dob_obj.day)
                    # If their birthday this year has passed, then
                    if today > birthday:
                        # Create their birthday using next year
                        birthday = datetime.date(this_year + 1, dob_obj.month, dob_obj.day)
                    # days til next birthday
                    days_until = (birthday - today).days
                    # age at next birthday
                    age = birthday.year - dob_obj.year
                    # Display the birthday as dd/mm/YYYY and the number of days until the birthday
                    print(f"{name:10} {birthday.strftime('%d/%m/%Y')} {days_until:>15} {age:>20}")
            else:
                print("No birthdays available")
        # Q 2(e)
        elif choice.lower()[0] == "c":
            birthdays.clear()
            print("Deleted all entries")
        # Q 2(f)
        elif choice.lower()[0] == "q":
            print("Goodbye")
            break
```

> [!NOTE]
> **Correction:** for this paper, rename it to services, renewal dates and years subscribed. That's the program in the Winter 2023/24 solutions, and the tested version in [../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py](../python/2023-2024-applied-scripting-scrp09005-repeat-solution.py) reproduces Figure 2-1 (run on 11 May 2023). Two other points:
>
> - The paper asks for a **date** object, so add `.date()` after `strptime(...)`.
> - The menu offers "[E]dit", which the paper doesn't ask for and the code doesn't handle.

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

### Answer 3.a

```python
import matplotlib.pyplot as plt

try:
    with open("hosting_performance.csv") as data_file:
except FileNotFoundError:
    print("Unable to open the file hosting_performance.csv")
```

### Question 3.b

**[2 Marks]**

Create one or more data structures to store the data from the file. The program will need to create visualisations based on:

- The frequencies of the OS values, i.e. how many companies are associated with each OS (dictionary)
- The DNS values, the Connect values and the Total values (lists)

### Answer 3.b

```python
total_list = []      # ½ mark each
dns_list = []
connect_list = []
os_freq_dict = {}
```

### Question 3.c

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 5 components and assign to 5 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; (you may assume that all values are in the correct format for converting).

### Answer 3.c

```python
with open("hosting_performance.csv") as data_file:
    data_file.readline()
    for line in data_file:
        try:
            company, os, dns, connect, total = line.strip().split(",")
            os_freq_dict[os] = os_freq_dict.get(os, 0) + 1
            dns_list.append(float(dns))
            connect_list.append(float(connect))
            total_list.append(float(total))
        except ValueError:
            print("Line is not in suitable format:", line)
```

> [!NOTE]
> The paper's file is `hosting_data.csv`. Moodle has both files, with the same contents. Aetna's `#0.001` raises `ValueError` here, so that company's line is reported and skipped, after its OS has already been counted. The tested version strips the `#`.

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 4 plots in 2 rows and 2 columns, with dimensions 20" x 20".

**2.** Display a suitable title for the overall figure.

### Answer 3.d

```python
fig, ax = plt.subplots(2, 2, figsize=(40, 40))                   # 1.5 marks
fig.suptitle("Hosting Performance of Fortune 100 Websites")      # ½ mark
```

> [!NOTE]
> **Correction:** the paper asks for 20" x 20", so `figsize=(20, 20)`.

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

### Answer 3.e

```python
# Histogram - 3 marks
ax[0,0].set_title("Histogram of Total Times")                    # 1/4 mark
ax[0,0].set_xlabel("Total Time")                                 # 1/4 mark
ax[0,0].set_ylabel("Frequency")                                  # 1/4 mark
intervals = [x / 10 for x in range(0, 16)]                       # 1/2 mark
ax[0,0].set_xticks(intervals)                                    # 1/4 mark
ax[0,0].set_yticks(range(16))                                    # 1/4 mark
ax[0,0].hist(total_list, ec="black", bins=intervals)             # 1.25 marks

# Box Plot - 2 marks
ax[0,1].set_title("Box Plot of Total Times")                     # 1/4 mark
ax[0,1].set_ylabel("Time in Seconds")                            # 1/4 mark
ax[0,1].boxplot(total_list, labels=["Total Time"], showmeans=True, meanline=True)  # 1.5 marks

# Scatter plot
ax[1,0].set_title("Scatter plot of DNS Time vs Connect Time")    # 1/4 mark
ax[1,0].set_xlabel("Connection Time")                            # 1/4 mark
ax[1,0].set_ylabel("DNS Lookup Time")                            # 1/4 mark
ax[1,0].scatter(connect_list, dns_list, marker=".")              # 1.25 marks

# Pie chart
ax[1,1].set_title("Operating Systems Share")                     # 1/4 mark
ax[1,1].pie(os_freq_dict.values(), labels=os_freq_dict.keys(), autopct="%.0f%%")  # 1.75 marks
```

> [!NOTE]
> - The paper asks for "Connect versus DNS", Connect on the y-axis. This plots it the other way round.
> - `labels=` in `boxplot` is called `tick_labels=` from Matplotlib 3.9.

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

In Debian Linux, a username must start with a lowercase letter, and can only be followed by lowercase letters, digits, underscore characters `_` and/or hyphens `-`.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Debian Linux username.

### Answer 4.a

```python
import re

while True:
    # input the username
    username = input("Enter a username or q to quit: ")
    if username == "q":
        break
    match = re.fullmatch("[a-z][-a-z0-9_]*", username)
    # check it there's a match
    if match:  # match object not None
        print("Valid Username")
    else:
        print("Not a valid Username")
```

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

### Answer 4.b

```python
import re

# Create an empty dictionary to store the usernames and amount exceeded
users_dict = {}
# Open the file
with open('exceeded_quota.log') as data_file:
    # For each line of the file
    for line in data_file:
        # Use a single regular expression to find every Username and the amount exceeded,
        # and capture both of these values separately.
        result = re.search(r"([a-z][-a-z0-9_]*)(\s\d+)", line)
        # Insert the Username and the amount exceeded into the dictionary.
        users_dict[result.group(1)] = int(result.group(2))
    # Determine and display the Username with the highest amount exceeded.
    print("Username with highest amount exceeded:", max(users_dict, key=users_dict.get))
```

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

### Answer 4.c

```python
import re

# Open the file
with open("exceeded_quota.log") as data_file:
    # read in the entire contents of the file
    contents = data_file.read()
    # Use a regular expression to find every Faculty and capture it
    faculties = re.findall("\d+\s([A-Za-z& ]+)", contents)
    # determine the frequencies
    unique_faculties = list(set(faculties))
    frequencies = {faculty: faculties.count(faculty) for faculty in unique_faculties}
    # display the county with the most properties
    print("Faculty with most users over the quota:", max(frequencies, key=frequencies.get))
```

> [!NOTE]
> Both give the paper's answers (tadhga; Science & Health, 21 of 73 users).
>
> - In 4(b) there's no `if result:`, so a line without a match crashes.
> - The pattern only works because `search` takes the leftmost match. A name with a lowercase word followed by a number would be read as the username.
> - Write the 4(c) pattern as a raw string (`r"\d+..."`).

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods and `shelve`, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
