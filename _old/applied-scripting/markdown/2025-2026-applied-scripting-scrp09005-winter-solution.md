# SCRP09005 Applied Scripting: Winter Examinations 2025/2026: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_EXAM_Solutions_Winter_2025_2026][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|------------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                         |                    |                     |
| **Created** | Nov 21, 2025 - 11:04:49                                          |                    |                     |
|             |                                                                  |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2025-2026-applied-scripting-scrp09005-winter-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2025-2026-applied-scripting-scrp09005-winter-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2025-2026-applied-scripting-scrp09005-winter-solution.py](../python/2025-2026-applied-scripting-scrp09005-winter-solution.py).
> The paper on its own: [185-scrp09005-37758-exam-winter-2025-2026](2025-2026-applied-scripting-scrp09005-winter-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored. Where it doesn't run or gives the wrong answer, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2025-2026-applied-scripting-scrp09005-winter-solution.py](../python/2025-2026-applied-scripting-scrp09005-winter-solution.py). They reproduce the paper's sample outputs from the module's own `bike_rentals.csv` and `payroll.txt`.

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

### Answer 1.a

**1.**

```python
def calc_issn_check_character(issn_digits):
    """
    Calculate the check digit for an ISSN (International
    Serial Number).

    Parameters
    ----------
    issn_digits : str
        The first seven digits of an ISSN (no hyphen).

    Examples
    --------
    >>> calc_issn_check_character("0378595")
    '5' # numeric check digit
    >>> calc_issn_check_character("0028086")
    '0' # zero check digit
    >>> calc_issn_check_character("2434561")
    'X' # check digit 10 represented by 'X'

    Returns
    -------
    str
        The calculated check digit ('0'-'9' or 'X').
    """
    total = 0
    for i, digit in enumerate(issn_digits):
        # Multiply the digit by its weighting and add to total
        total += int(digit) * (8 - i)
    # Calculate the remainder after dividing by 11
    remainder = total % 11
    # determine the check character
    check_value = 11 - remainder
    print(f"{total=} {remainder=}")
    if check_value == 10:
        return "X"
    elif check_value == 11:
        return "0"
    else:
        return str(check_value)
```

> [!NOTE]
> **Correction:** the doctests fail as printed. The leftover `print(f"{total=} {remainder=}")` adds a line to every result, and doctest compares `'5' # numeric check digit` literally, comment and all. Remove the `print` and the comments after the expected values.

**2.**

```python
def is_valid_issn(issn):
    return len(issn) == 8 and issn[:7].isdigit() and \
        issn[-1] == calc_issn_check_character(issn[:7])
```

**3.**

```python
def test_is_valid_issn():
    assert is_valid_issn("03785955")

def test_is_valid_issn_invalid():
    assert not is_valid_issn("13785955")
    assert not is_valid_issn("0378595")
    assert not is_valid_issn("037859555")
    assert not is_valid_issn("A3785955")
```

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

### Answer 1.b

**1.**

```python
def convert_euro_to_gbp(rate, amount_eur=1):
    return amount_eur * rate
```

**2.**

```python
def test_convert_euro_to_gbp():
    assert convert_euro_to_gbp(1) == 1
    assert convert_euro_to_gbp(0.87, 0.1) == pytest.approx(0.087)
```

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

### Answer 2.a

```python
def allocate_receivers1(names):
    shuffle(names)
    kris_kindle = {}

    for i, name in enumerate(names[:-1]):
        kris_kindle[name] = names[i + 1]

    kris_kindle[names[-1]] = names[0]

    return kris_kindle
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

### Answer 2.b

```python
def is_valid_allocation(my_dict):
    for key, value in my_dict.items():
        if key == value:
            return False
    else:
        return True

def allocate_receivers2(names):
    while True:
        # Randomly assign by shuffling the list of names
        recipients = names.copy()
        shuffle(recipients)
        # create an empty dictionary
        kris_kindle = {}
        # assign to the dictionary
        for giver, receiver in zip(names, recipients):
            kris_kindle[giver] = receiver
        # check all givers and receivers are different
        if is_valid_allocation(kris_kindle):
            return kris_kindle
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

### Answer 2.c

```python
def allocate_receivers3(names):
    while True:
        allocation = {}
        for giver in names:
            #print(f"Starting allocation for {giver=}")
            possible_recipients.remove(giver)
            for assigned in allocation.values():
                if assigned in possible_recipients:
                    possible_recipients.remove(assigned)
            if not possible_recipients:  # empty list
                break  # Dead end, retry outer loop
            receiver = choice(possible_recipients)
            allocation[giver] = receiver
        else:
            return allocation
```

> [!NOTE]
> **Correction:** `possible_recipients` is never created, so this raises `NameError`. The paper's first step inside the `for` loop is missing: "Create a copy of the givers list as receivers".
>
> ```python
>         for giver in names:
>             possible_recipients = names.copy()
>             possible_recipients.remove(giver)
> ```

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

### Answer 2.d

```python
def time_allocation_function(allocator, names, reps=1000):
    start = perf_counter()
    for i in range(reps):
        allocator(names)
    end = perf_counter()
    return
```

> [!NOTE]
> **Correction:** it returns `None`. The question asks for the total time, so the last line is `return end - start`.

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

### Answer 3.a

```python
try:
    with open("bike_rental.csv") as data_file:
        # --- Dictionaries for aggregation ---
        season_totals = {}   # key = season, value = total rentals
        day_totals = {}      # key = day, value = total rentals
        day_counts = {}      # key = day, value = number of days
        monthly_totals = {}  # key = month, value = total rentals

        # --- Lists for plots that need individual values ---
        temps_list = []    # temperature for scatter
        rentals_list = []  # rentals for scatter, histogram, boxplot
except FileNotFoundError:
    print("File bike_rentals.csv not found.")
else:
```

### Question 3.b

**[5 Marks]**

**1.** Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 5 components and assign to 5 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting and calculating as required; (you may assume that all numeric values are in the correct format for converting).

**2.** Calculate the average rental per day of the week and store the results in a dictionary.

### Answer 3.b

```python
        header = data_file.readline()  # skip header

        for line in data_file:
            try:
                season, month, day, temp, rentals = line.strip().split(',')
            except ValueError:
                continue  # skip this line if format invalid

            # Append to lists for scatter, boxplot, histogram
            temps_list.append(float(temp))
            rentals_list.append(int(rentals))

            # Aggregate totals per season
            season_totals[season] = season_totals.get(season, 0) + rentals

            # Aggregate totals and counts per day
            day_totals[day] = day_totals.get(day, 0) + rentals
            day_counts[day] = day_counts.get(day, 0) + 1

            # Aggregate totals per month
            monthly_totals[month] = monthly_totals.get(month, 0) + rentals

        # --- Compute average rentals by day ---
        day_avg = {day: day_totals[day] / day_counts[day] for day in day_totals}
```

> [!NOTE]
> **Corrections:**
>
> - The file is `bike_rentals.csv`, not `bike_rental.csv`.
> - The `with` block closes the file as soon as Part (a) ends. Part (b) has to stay inside it, or use `data_file = open(...)` in the `try`.
> - `rentals` is still a string when it's added to the totals: `0 + "985"` raises `TypeError`. Convert it once, with `rentals = int(rentals)`, before it's used.
> - The question asks for a message when a line doesn't split. Print one before the `continue`.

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

### Answer 3.c

```python
# --- Create 3x2 figure ---
fig, ax = plt.subplots(3, 2, figsize=(13, 15))
fig.suptitle("Bike Rentals")

# 1. Pie chart: rentals per season
ax[0,0].pie(season_totals.values(), labels=season_totals.keys(), autopct='%.0f%%')
ax[0,0].set_title("Total Rentals by Season")

# 2. Bar chart: average rentals by day
ax[0,1].bar(list(day_avg.keys()), list(day_avg.values()))
ax[0,1].set_ylabel("Average Rentals")
ax[0,1].set_title("Average Rentals by day")

# 3. Scatter plot: rentals vs temperature
ax[1,0].scatter(x=temps_list, y=rentals_list, s=5)
ax[1,0].set_xlabel("Temperature (°C)")
ax[1,0].set_ylabel("Bike Rentals")
ax[1,0].set_title("Bike Rentals vs Temperature")

# 4. Box plot: distribution of rentals
ax[1,1].boxplot(rentals_list, tick_labels=["All Days"], showmeans=True, meanline=True)
ax[1,1].set_ylabel("Bike Rentals")
ax[1,1].set_title("Distribution of Daily Rentals")

# 5. Histogram: rental counts
bins = list(range(0, max(rentals_list) + 1000, 1000))
ax[2,0].hist(rentals_list, bins, edgecolor='black')
ax[2,0].set_xlabel("Bike Rentals")
ax[2,0].set_ylabel("Frequency")
ax[2,0].set_title("Histogram of Daily Rentals")
ax[2,0].set_xticks(bins)

# 6. Line plot: monthly total rentals
ax[2,1].plot(list(monthly_totals.keys()), list(monthly_totals.values()))
ax[2,1].set_xlabel("Month")
ax[2,1].set_ylabel("Total Rentals")
ax[2,1].set_title("Monthly Total Bike Rentals")
```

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

### Answer 4.a

```python
service_number = input("Enter a Service Number: ").strip()

if re.fullmatch(r"[A-Z][0-9]{5}", service_number):
    print("Up to 1960")
elif re.fullmatch(r"[0-9]{9}", service_number):
    print("1960-1990")
elif re.fullmatch(r"[A-Z][0-9]{8}", service_number):
    print("Since 1990s")
else:
    print("Not valid")
```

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

### Answer 4.b

```python
# Create an empty dictionary to store Service Number and Salary
salaries = {}

# Open the payroll file
with open("payroll.txt", "r", encoding="utf-8") as file:
    for line in file:
        # Regex to capture Service Number and Salary
        # Service Number: letter+digits (pre/post 1960) OR 9 digits (1960-1990)
        # Salary: decimal number
        match = re.search(r"([A-Z]\d{5,8}|\d{9}).*?(\d+\.\d{2})", line)
        if match:
            service_number = match.group(1)
            salary = float(match.group(2))
            salaries[service_number] = salary

# Find the Service Number with the highest salary
highest_service_number = max(salaries, key=salaries.get)
print(f"Service Number with highest salary: {highest_service_number}")
print(f"Salary: {salaries[highest_service_number]:.2f}")
```

> [!NOTE]
> **Correction:** it prints the right answer for the module's `payroll.txt`, but two parts of the pattern are loose.
>
> - `\d+\.\d{2}` needs two decimal places, and three lines have one: `66385.9`, `65090.7` and `65437.5`. On those lines `.*?` runs on past the salary, finds nothing, and the person is left out.
> - `[A-Z]\d{5,8}` also accepts six or seven digits after the letter, which isn't a Service Number.
>
> A tighter pattern, used in the tested version: `r"\b([A-Z]\d{5}|[A-Z]\d{8}|\d{9})\s+(\d+(?:\.\d+)?)\b"`.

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

### Answer 4.c

```python
# Open and read the entire file
with open("payroll.txt", "r", encoding="utf-8") as file:
    contents = file.read()

# Regex to match sequence of letters and spaces at end of each line
# Assumes province is at the end of the line
#provinces_found = re.findall(r"([A-Za-z ]+)$", contents, re.MULTILINE)
# Regex to match sequence of letters and spaces after salary
provinces_found = re.findall(r"\d+\.\d{2}\s+([A-Za-z ]+)", contents)

# Count frequency of each province
province_counts = {}
for province in provinces_found:
    province_counts[province] = province_counts.get(province, 0) + 1

top_province = max(province_counts, key=province_counts.get)
print(f"Province with most Service personnel: {top_province}")
print(f"Number of personnel: {province_counts[top_province]}")
```

> [!NOTE]
> **Correction:** the same two-decimal-place pattern skips the same three lines here, so their provinces aren't counted (47 of the 50 lines are matched). The tested version anchors on the end of each line instead: `re.findall(r"\d\s+([A-Za-z][A-Za-z ]*[A-Za-z])\s*$", contents, re.MULTILINE)`. Both give Newfoundland and Labrador, 8.

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices:

| Appendix  | Contents                                                                                                                                    |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| I(a)-(c)  | Python string methods, string functions, and the `string` module's variables                                                                |
| II(a)-(c) | The `random` module, list/dict methods and `shelve`, and the `datetime` module                                                              |
| III       | Matplotlib (`plt.subplots`, `fig.suptitle`, `ax.bar`/`barh`/`boxplot`/`hist`/`pie`/`plot`/`scatter`/`violinplot`, titles, labels and ticks) |
| IV(a)-(b) | Regular expression syntax, and the `re` module's functions and flags                                                                        |

The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
