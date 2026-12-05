# SCRP09005 Applied Scripting: Autumn (Repeat) Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_Solutions_Autumn_Repeat_2024_2025][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                           |                    |                     |
| **Created** | Oct 30, 2024 - 11:00:34                                            |                    |                     |
|             |                                                                    |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.py](../python/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.py).
> The paper on its own: [182-scrp09005-37758-exam-autumn-repeat-2024-2025](2024-2025-applied-scripting-scrp09005-autumn-repeat-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored. The marking scheme is given above each part, and per-line marks are kept as comments. Where it doesn't run or gives the wrong answer, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.py](../python/2024-2025-applied-scripting-scrp09005-autumn-repeat-solution.py). They reproduce the paper's sample outputs from the module's own `footballer_data.csv` and `transfers.log`.

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Autumn (Repeat) Examinations 2024/2025**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37758 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[9 Marks]**

For part (a), you may not import any modules, functions or features.

The Luhn algorithm is a simple method used to validate a variety of identification numbers. The Luhn sum is computed as follows (see Figure 1 for worked examples):

- Start at the leftmost digit
- Moving right, double the value of every second digit (not including the leftmost digit); the other digits are left unchanged.
- Sum the values of the resulting digits. This is the Luhn sum.

**1.** Write a Python function which takes a single string parameter representing a series of digits and returns an integer representing the standard sum of the digits. Include a suitable documentation string for this function.

**2.** Write a Python function which takes a single string parameter representing a series of digits and returns an integer representing the Luhn sum of the digits. Include a suitable documentation string for this function.

### Answer 1.a

**Part (i), 4 marks:** 1 mark for the function header, 1½ marks for the documentation string, 1½ marks for the function body.

```python
def sum_digits(digit_str):
    """
    Sum a series of digits

    Parameters
    ----------
    digit_str : str
        A string representing a series of digits.

    Returns
    -------
    total : int
        The sum of the digits.
    """
    total = 0
    for digit in digit_str:
        total += int(digit)
    return total
```

**Part (ii), 5 marks:** 1 mark for the function header, 1½ marks for the documentation string, 2½ marks for the function body.

```python
def calc_luhn_sum(sin):
    """
    Calculate the Luhn Sum of a series of digits

    Parameters
    ----------
    sin : str
        A series of digits, such as a Canadian Social Insurance Number.

    Returns
    -------
    int
        The Luhn Sum of the digits.
    """
    digit_str = ""
    for i in range(len(sin)):
        if i % 2 == 0:
            digit_str += sin[i]
        else:
            digit_str += str(int(sin[i]) * 2)
    return sum_digits(digit_str)
```

### Question 1.b

**[4 Marks]**

The Canadian Social Insurance Number (SIN) is a 9-digit national identification number. A SIN can be validated using the Luhn algorithm. For a valid SIN, the Luhn sum will be evenly divisible by 10.

Write a Python function which takes a single string parameter representing a SIN and then returns a boolean value indicating whether or not the SIN is valid, using the function from part (a)(ii). Include a suitable documentation string for this function.

### Answer 1.b

1 mark for the function header, 1½ marks for the documentation string, 1½ marks for the function body.

```python
def is_valid_sin(sin):
    """
    Validate a Canadian Social Insurance Number

    Parameters
    ----------
    sin : str
        A series of digits, such as a Canadian Social Insurance Number.

    Returns
    -------
    bool
        True if the SIN is valid, False otherwise.
    """
    # check the length, all characters are digits and Luhn sum is evenly divisible by 10
    if len(sin) == 9 and sin.isdigit() and calc_luhn_sum(sin) % 10 == 0:
        return True
    else:
        return False
```

### Question 1.c

**[7 Marks]**

For Part (c) you may only import the pytest module and the functions from Part (a).

**1.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs and expected outputs:

| Input         | Expected Output |
|---------------|-----------------|
| `"046454286"` | `50`            |
| `"130692544"` | `40`            |

**2.** Write PyTest unit tests for the function in Part (b), with the following inputs and expected outputs:

| Input           | Expected Output |
|-----------------|-----------------|
| `"046454286"`   | `True`          |
| `"046454287"`   | `False`         |
| `"13069254403"` | `False`         |
| `"X46454286"`   | `False`         |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

**Fig 1: Worked Examples of the Luhn Sum**

Example 1

```text
046454286   <--- A fictitious, but valid, SIN.
121212121   <--- Multiply every second digit by 2.

The result of the multiplication is:
0 8 6 8 5 8 2 16 6

Then, add all of the digits together (note that 16 is 1+6):
0 + 8 + 6 + 8 + 5 + 8 + 2 + 1+6 + 6 = 50
```

Example 2

```text
130692544   <--- Another fictitious, but valid, SIN.
121212121   <--- Multiply every second digit by 2.

The result of the multiplication is:
1 6 0 12 9 4 5 8 4

Then, add all of the digits together (note that 12 is 1+2):
1 + 6 + 0 + 1+2 + 9 + 4 + 5 + 8 + 4 = 40
```

### Answer 1.c

½ mark for each import (total 1½), 1 mark for each test function, 1½ marks for part (iii).

```python
import pytest
from as_2024_25_luhn_algorithm_validate_canadian_sin import calc_luhn_sum, is_valid_sin

def test_calc_luhn_sum_50():
    assert calc_luhn_sum("046454286") == 50

def test_calc_luhn_sum_40():
    assert calc_luhn_sum("130692544") == 40

def test_is_valid_sin():
    assert is_valid_sin("046454286") == True

def test_is_valid_sin_wrong_checksum():
    assert is_valid_sin("046454287") == False

def test_is_valid_sin_too_many_digits():
    assert is_valid_sin("1306925440") == False

if __name__ == "__main__":
    pytest.main(["-v", __file__])
```

> [!NOTE]
> The paper also asks for `"13069254403"` and `"X46454286"`, which aren't tested here. Both return `False`.

## Question 2

**[Total Marks: 20]**

### Question 2.a

**[12 Marks]**

For Part (a) you may import `ascii_lowercase` from the `string` module, and `shuffle` from the `random` module, or any other feature from the `random` module you wish to use. You may not import anything else.

A Simple Substitution Cipher involves replacing each letter in a plaintext message with another symbol from a substitution alphabet, also known as the cipher alphabet. One implementation involves randomly shuffling the letters of the alphabet to create the cipher alphabet. Each letter of the plaintext is then replaced by a letter from the randomly shuffled alphabet. See Figure 2.1.

Implement the above cipher in Python as follows:

**1.** Write a function which returns a dictionary representing the cipher key: each dictionary key is a letter of the lowercase alphabet and the corresponding value is a letter of the shuffled alphabet.

**2.** Write a function which takes a single dictionary parameter representing the cipher key and returns a dictionary containing the reverse key where the keys and values from the cipher key are swapped.

**3.** Write a function which takes two parameters, the cipher key dictionary and a string representing the plaintext message to be enciphered and returns the ciphertext created by replacing each letter of the plaintext with the corresponding letter from the cipher key. The plaintext should be converted to lowercase, and any non-alphabetic characters should be ignored.

### Answer 2.a

**Part (i), 4 marks**

```python
from string import ascii_lowercase                       # ½ mark
from random import shuffle                               # ½ mark

def create_cipher_key():                                 # ½ mark
    cipher_key = {}                                      # ½ mark
    shuffled_alphabet = list(ascii_lowercase)            # ½ mark
    shuffle(shuffled_alphabet)                           # ½ mark
    for index, letter in enumerate(ascii_lowercase):     # 1 mark
        cipher_key[letter] = shuffled_alphabet[index]    # ½ mark
    return cipher_key                                    # ½ mark
```

**Part (ii), 3 marks**

```python
def get_reverse_key(cipher_key):                         # ½ mark
    return {v: k for k, v in cipher_key.items()}         # 2½ marks
```

**Part (iii), 5 marks** *(printed as "Part (ii)")*

```python
def encipher(cipher_key, plaintext):                              # 1 mark
    ciphertext = ""                                               # ½ mark
    for index, character in enumerate(plaintext.lower()):         # 1½ marks
        if character in ascii_lowercase:                          # ½ mark
            ciphertext += cipher_key[character]                   # 1 mark
    return ciphertext                                             # ½ mark
```

### Question 2.b

**[8 Marks]**

For Part (b)(ii) you may import `ascii_lowercase` from the `string` module. You may not import anything else.

A Polyalphabetic Substitution Cipher involves using multiple cipher alphabets when enciphering. For example, in the 15th Century Leon Alberti proposed alternating between two cipher alphabets: the first letter is enciphered using the first cipher alphabet, the second letter is enciphered using the second cipher alphabet; the third letter is enciphered using the first cipher alphabet, and the fourth letter is enciphered using the second cipher alphabet, and so on. See Figure 2.2.

**1.** Write a function which implements the Alberti Cipher: the function should take two dictionary parameters representing two cipher keys, based on two cipher alphabets, and a string representing the plaintext message to be enciphered and returns the ciphertext created by replacing each letter of the plaintext with the corresponding letter from the appropriate cipher key, alternating between them for each letter. The plaintext should be converted to lowercase, and any non-alphabetic characters should be ignored.

**2.** Write a program which implements the Alberti Cipher as follows:

- Input a plaintext message to be enciphered
- Generate two separate cipher key dictionaries using the function from Part (a)(i)
- Encipher the plaintext using the function from Part (b)(i) and display the ciphertext.

Fig 2.1: The Simple Substitution Cipher

|                        |                              |
|------------------------|------------------------------|
| Lowercase alphabet     | `abcdefghijklmnopqrstuvwxyz` |
| Cipher alphabet        | `wxdchpzneqatflumvoyskrbjgi` |
| Plaintext              | Hello World                  |
| Lowercase letters only | `helloworld`                 |
| Ciphertext             | `nhttubuotc`                 |

Fig 2.2: The Alberti Cipher

|                        |                              |
|------------------------|------------------------------|
| Lowercase alphabet     | `abcdefghijklmnopqrstuvwxyz` |
| Cipher alphabet        | `wxdchpzneqatflumvoyskrbjgi` |
| Cipher alphabet 2      | `mxhcfridovpnzywatqlgkujebs` |
| Plaintext              | Hello World                  |
| Lowercase letters only | `helloworld`                 |
| Ciphertext             | `nftnubwonc`                 |

The figures also show the two cipher keys as dictionaries, `{'a': 'w', 'b': 'x', ... 'z': 'i'}` and `{'a': 'm', 'b': 'x', ... 'z': 's'}`, the cipher alphabets above paired with the lowercase alphabet.

> [!NOTE]
> The ciphertext in Figure 2.2 alternates on the position in the plaintext, space included, not on the letter count: the 'w' of "World" is at index 6, so it uses the first cipher alphabet.

**Sample Output**

Fig 2-3: Sample Output from Question 2(b)(ii)

```text
Enter the message to be enciphered: Hello World
The ciphertext is: nftnubwonc
```

### Answer 2.b

**Part (i), 6 marks**

```python
from string import ascii_lowercase  # assume already imported

def alberti_cipher(cipher_key1, cipher_key2, plaintext):          # 1½ marks
    ciphertext = ""                                               # ½ mark
    for index, character in enumerate(plaintext.lower()):         # 1½ marks
        if character in ascii_lowercase:                          # ½ mark
            if index % 2 == 0:                                    # ½ mark
                ciphertext += cipher_key1[character]              # ½ mark
            else:                                                 # ½ mark
                ciphertext += cipher_key2[character]              # ½ mark
    return ciphertext                                             # ½ mark
```

> [!NOTE]
> This alternates on the position in the plaintext, spaces and punctuation included. That's what Figure 2.2 does (`nftnubwonc`), though the question's wording, "alternating between them for each letter", reads as counting letters only.

**Part (ii), 2 marks**

```python
if __name__ == "__main__":
    # alberti cipher
    cipher_key1 = create_cipher_key()                                  # ½ mark
    cipher_key2 = create_cipher_key()                                  # ½ mark
    plaintext = input("Enter the message to be enciphered: ")          # ½ mark
    print("The ciphertext is:",                                        # ½ mark
          alberti_cipher(cipher_key, cipher_key2, plaintext))          # 1 mark
```

> [!NOTE]
> **Correction:** `cipher_key` is never defined, so this raises `NameError`. It should be `cipher_key1`. (The marks printed for (ii) add up to 3, not 2.)

## Question 3

**[Total Marks: 20]**

The term Relative Age Effect (RAE) is used to describe a bias, evident in elite sport and academia, where participation is higher amongst those born earlier in the year. The file `footballers_data.csv` is a comma-separated-values file containing data on football players. The following is an extract:

Figure 3-1: Excerpt of the footballers_data.csv file

| Year | Month | Day | Quarter | Games Played |
|------|-------|-----|---------|--------------|
| 1996 | 9     | 7   | 3       | 0            |
| 1997 | 6     | 26  | 2       | 0            |
| 1996 | 7     | 22  | 3       | 5            |
| 1997 | 10    | 1   | 4       | 4            |
| 1998 | 4     | 1   | 2       | 0            |
| 1996 | 9     | 9   | 3       | 7            |
| 1998 | 1     | 13  | 1       | 0            |

Each data line contains a players' date of birth (as year, month and day of the month), the year quarter corresponding to their date of birth, and the number of games they played.

Write a Python program to visualise the data, as follows:

### Question 3.a

**[2 Marks]**

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other modules or features.

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Answer 3.a

```python
import matplotlib.pyplot as plt                                # ½ mark
try:                                                           # ½ mark
    with open("footballer_data.csv") as data_file:             # ½ mark
except FileNotFoundError:                                      # ½ mark
    print("Unable to open the file footballer_data.csv")       # ½ mark
```

### Question 3.b

**[3 Marks]**

Create and initialise the following data structures to store the data from the file:

- A dictionary representing the frequencies of the month values; initialise the keys to the numbers 1-12 and the corresponding frequency values (number of players born in that month) to zero.
- A dictionary representing the frequencies of the quarter values; initialise the keys to the numbers 1-4 and the corresponding frequency values (number of players born in that quarter) to zero.
- A dictionary which contains as keys the quarter numbers 1-4 and as values the lists of the values of games played by players born in each quarter, initialised to empty lists.

### Answer 3.b

```python
months_freq_dict = {i: 0 for i in range(1, 13)}                # 1 mark
quarters_freq_dict = {i: 0 for i in range(1, 5)}               # 1 mark
games_played_by_quarter_dict = {i: [] for i in range(1, 5)}    # 1 mark
```

### Question 3.c

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 5 components and assign to 5 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting as required; (you may assume that all values are in the correct format for converting).

### Answer 3.c

```python
        data_file.readline()                                                    # ½ mark
        for line in data_file:                                                  # ½ mark
            try:                                                                # ½ mark
                year, month, day, quarter, games = line.split(",")              # 1 mark
                months_freq_dict[int(month)] += 1                               # ½ mark
                quarters_freq_dict[int(quarter)] += 1                           # ½ mark
                games_played_by_quarter_dict[int(quarter)].append(int(games))  # 1 mark
            except ValueError:                                                  # ½ mark
                print("Line is not in suitable format:", line)                  # ½ mark
```

> [!NOTE]
> **Correction:** Part (a) is a syntax error on its own, because the `with` has no body. Part (c) goes inside it, and the dictionaries from Part (b) go before it.

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in a single column, with dimensions 10" x 30".

**2.** Display a suitable title for the overall figure.

### Answer 3.d

```python
fig, ax = plt.subplots(3, figsize=(10, 40))           # 1½ marks
fig.suptitle("Relative Age Effect in Football")       # ½ mark
```

> [!NOTE]
> **Correction:** the paper asks for 10" x 30", so `figsize=(10, 30)`.

### Question 3.e

**[8 Marks]**

Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A bar chart of the number of players born in each month of the year
- A pie chart of the percentage number of players in each quarter, showing the percentages.
- Box plots of the number of games played for players born in each quarter

**Sample Output**

Fig 3-2: Sample Output from Part 3(e)

![Fig 3-2: Sample output from Part 3(e)](images/scrp09005-37758-exam-autumn-repeat-2024-2025-m-d928527/p07-1.png)

### Answer 3.e

```python
# a bar chart of players by month                                    3 marks
ax[0].set_title("Players by Birth Month")                            # ½ mark
ax[0].set_ylabel("Number of Players")                                # ½ mark
ax[0].set_xlabel("Birth Month")                                      # ½ mark
ax[0].set_xticks(list(months_freq_dict.keys()))                      # ½ mark
ax[0].bar(months_freq_dict.keys(), months_freq_dict.values())        # 1 mark

# Pie chart of players by quarter                                    2 marks
ax[1].set_title("Players by Birth Quarter")                          # ½ mark
ax[1].pie(quarters_freq_dict.values(),
          labels=quarters_freq_dict.keys(), autopct="%.0f%%")        # 1½ marks

# box plots of the games played by quarter                           3 marks
ax[2].set_title("Games Played by Birth Quarter")                     # ½ mark
ax[2].set_ylabel("Games Played")                                     # ½ mark
ax[2].set_xlabel("Birth Quarter")                                    # ½ mark
ax[2].boxplot(games_played_by_quarter_dict.values(),
              games_played_by_quarter_dict.keys())                   # 1½ marks
```

> [!NOTE]
> **Correction:** `boxplot`'s second positional parameter is `notch`, not the labels, and it needs a list rather than a dictionary view. Use `ax[2].boxplot(list(games_played_by_quarter_dict.values()), tick_labels=list(games_played_by_quarter_dict.keys()))`.

## Question 4

**[Total Marks: 20]**

For the programs in this question you may import Python's `re` (regular expression) module. You may not import any other libraries, modules or features.

### Question 4.a

**[6 Marks]**

A University's Student ID has the following format: one or two uppercase letters, followed by six digits, followed by either a digit or the letter A, e.g. X1234568 or BC123456A.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is a valid Student ID.

### Answer 4.a

```python
# Applied Scripting Repeat Exam 2024_25
# Exam Question 4a: Student IDs (6 marks)
# Based on Hong Kong ID
# https://en.wikipedia.org/wiki/Hong_Kong_identity_card
import re                                                          # ½ mark

while True:                                                        # ½ mark
    # input the student id
    student_id = input("Enter a student_id or q to quit: ")       # ½ mark
    if student_id == "q":                                          # ½ mark
        break                                                      # ½ mark
    match = re.fullmatch("[A-Z]{1,2}\d{6}[0-9A]", student_id)      # 3 marks
    # check it there's a match
    if match:  # match object not None                             # ½ mark
        print("Valid Student ID")                                  # ½ mark
    else:                                                          # ½ mark
        print("Not a valid Student ID")                            # ½ mark
```

### Question 4.b

**[7 Marks]**

The file `transfers.log` contains information on network data usage by students. Each line of the file contains the following:

```text
Faculty␣Student ID␣Amount Transferred
e.g.  Engineering and Informatics␣RL9701428␣704
      Applied Sciences and Technology␣H235481A␣18550
```

Faculty contains letters and one or more spaces; Amount Transferred (an integer) represents the amount of data transferred by each student in MB. The character ␣ indicates a space separating the components on the line.

Write a Python program which uses a regular expression and a dictionary to determine the user with the highest amount transferred and display their Student ID, as follows:

- Create an empty dictionary to store each username and the associated amount transferred
- Open the `transfers.log` file.
- For each line of the file:
  - Use a single regular expression to find the Student ID and the amount transferred in the line, and capture both of these values separately.
  - Insert the Student ID and the amount transferred into the dictionary.
- Determine and display the Student ID with the highest amount transferred and the corresponding amount.

### Answer 4.b

```python
# Applied Scripting Repeat Exam 2024_25
# Exam Question 4b Student with highest amount transferred 7 marks
import re                                                          # ½ mark
# Create an empty dictionary to store the student ids and amount transferred
students_dict = {}                                                 # ½ mark
regex = re.compile(r"([A-Z]{1,2}\d{6}[0-9A]) (\d+)")               # 2 marks
# Open the file
with open('transfers.log') as data_file:                           # ½ mark
    # For each line of the file
    for line in data_file:                                         # ½ mark
        # Use a single regular expression to find every student id and the amount transferred,
        # and capture both of these values separately.
        result = re.search(regex, line)                            # 1 mark
        # if there's a match
        if result:                                                 # ½ mark
            # Insert the student id and the amount transferred into the dictionary.
            students_dict[result.group(1)] = int(result.group(2))  # 1 mark
# Determine and display the student id with the highest amount transferred.
student_id = max(students_dict, key=students_dict.get)             # ½ mark
print(f"Student with ID {student_id} had the highest amount transferred {students_dict[student_id]}")  # ½ mark
```

### Question 4.c

**[7 Marks]**

Write a Python program which uses a regular expression and a dictionary to determine and display the Faculty associated with the highest number of students in the file, as follows:

- Open the `transfers.log` file.
- Read in the entire contents of the file.
- Use a regular expression to find every Faculty in the contents and capture them; this returns a list of the Faculties.
- Determine the frequency of each Faculty in the list and assign the Faculty and its frequency to a dictionary.
- Display the Faculty associated with the highest frequency and the corresponding frequency.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter a student_id or q to quit: RL9701428
Valid Student ID
Enter a student_id or q to quit: H235481A
Valid Student ID
Enter a student_id or q to quit: XY1234567
Valid Student ID
Enter a student_id or q to quit: C123456A
Valid Student ID
Enter a student_id or q to quit: X123456
Not a valid Student ID
Enter a student_id or q to quit: BC123456
Not a valid Student ID
Enter a student_id or q to quit: X12345678
Not a valid Student ID
Enter a student_id or q to quit: X1234567A
Not a valid Student ID
Enter a student_id or q to quit: X123456B
Not a valid Student ID
Enter a student_id or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Student with ID KG9371558 had the highest amount transferred 49986
```

Fig 4-3: Sample Output from Part (c)

```text
Business and Humanities had most students: 156
```

### Answer 4.c

```python
# Applied Scripting Repeat Exam 2024_25
# Question 4c Faculty with most students
import re                                                                       # ½ mark
# Open the file
with open("transfers.log") as data_file:                                        # ½ mark
    # read in the entire contents of the file
    contents = data_file.read()                                                 # ½ mark
# Use a regular expression to find every Faculty and capture it
faculties = re.findall("([A-Za-z ]+) [A-Z]{1,2}\d{6}[0-9A]", contents)          # 3 marks
# determine the frequencies
unique_faculties = list(set(faculties))                                         # ½ mark
frequencies = {faculty: faculties.count(faculty) for faculty in unique_faculties}  # ½ mark
# display the faculty with the most students
max_faculty = max(frequencies, key=frequencies.get)                             # ½ mark
print(f"{max_faculty} had most students: {frequencies[max_faculty]}")           # ½ mark
```

> [!NOTE]
> Both programs give the paper's outputs from all 1000 lines (KG9371558, 49986; Business and Humanities, 156). Write the patterns as raw strings (`r"..."`) to avoid `SyntaxWarning` in Python 3.12 and later. Calling `faculties.count()` once per faculty reads the whole list each time, where `frequencies.get(faculty, 0) + 1` in one pass doesn't.

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
