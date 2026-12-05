# SCRP09005 Applied Scripting: Winter Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37758_Solutions_Winter_2024_2025][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                    |                    |                     |
| **Created** | Oct 30, 2024 - 10:31:07                                     |                    |                     |
|             |                                                             |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2024-2025-applied-scripting-scrp09005-winter-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-applied-scripting-scrp09005-winter-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2024-2025-applied-scripting-scrp09005-winter-solution.py](../python/2024-2025-applied-scripting-scrp09005-winter-solution.py).
> The paper on its own: [184-scrp09005-37758-exam-winter-2024-2025](2024-2025-applied-scripting-scrp09005-winter-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored. The marking scheme is given above each part, and per-line marks are kept as comments. Where it doesn't run or gives the wrong answer, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2024-2025-applied-scripting-scrp09005-winter-solution.py](../python/2024-2025-applied-scripting-scrp09005-winter-solution.py).

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Winter Examinations 2024/2025**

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

The IMO number of the International Maritime Organization consists of the three letters "IMO" followed by a seven-digit number, which itself consists of a six-digit unique identification number followed by a check digit.

The integrity of an IMO number can be verified using its check digit. This is done by multiplying each of the first six digits by a factor of 7 to 2 corresponding to their position from left to right. The rightmost digit of this sum is the check digit. For example, for IMO9074729:

(9×7) + (0×6) + (7×5) + (4×4) + (7×3) + (2×2) = 139

The rightmost digit of the result, 139, is 9, which is equal to the check digit.

For part (a), you may not import any modules, functions or features.

**1.** Write a Python function which takes a single string parameter representing the seven digits of an IMO number and returns a boolean value indicating whether or not the check digit is correct. Include a suitable documentation string for this function.

**2.** Write a Python function which takes a single string parameter representing an IMO number and returns a boolean value indicating whether or not it is a valid IMO number, according to the above definition. Include a suitable documentation string for this function.

### Answer 1.a

**Part (i), 5 marks:** 1 mark for the function header, 1½ marks for the documentation string, 2½ marks for the function body.

```python
def is_correct_imo_check_digit(imo_digits):
    """
    Check the integrity of an IMO number using the check digit

    Parameters
    ----------
    imo_digits : string
        The seven digits on the IMO number.

    Returns
    -------
    boolean
        True if the check digit is correct, false otherwise.
    """
    total = 0
    for index in range(7, 1, -1):
        total += index * int(imo_digits[7 - index])
    return str(total)[-1] == imo_digits[-1]
```

**Part (ii), 4 marks:** 1 mark for the function header, 1½ marks for the documentation string, 1½ marks for the function body.

```python
def is_valid_imo_number(imo_number):
    """
    Check if an IMO number is valid

    Parameters
    ----------
    imo_digits : string
        The 10-character IMO number.

    Returns
    -------
    boolean
        True if the IMO number is valid, false otherwise.
    """
    if len(imo_number) == 10 and imo_number.startswith("IMO") \
            and imo_number[3:].isdigit() \
            and is_correct_imo_check_digit(imo_number[3:]):
        return True
    else:
        return False
```

> [!NOTE]
> The docstring names the parameter `imo_digits`, but the parameter is `imo_number`.

### Question 1.b

**[3 Marks]**

Write a Python program which repeatedly prompts for an IMO number, and uses the function from part (a)(ii) to check whether or not the input is a valid IMO number, until the user chooses to quit.

### Answer 1.b

½ mark each for the `while`, `if`, `break`, `elif`, the `input`, the two `print`s and the `else`; `if __name__ == "__main__":` is optional (½ mark).

```python
while True:
    imo_number = input("Enter the IMO number or q to quit: ")
    if imo_number == "q":
        break
    elif is_valid_imo_number(imo_number):
        print("Valid IMO number")
    else:
        print("Not a valid IMO number")
```

### Question 1.c

**[8 Marks]**

For Part (c) you may only import pytest and the functions from Part (a), and nothing else.

**1.** Write PyTest unit tests for the function in Part (a)(i), with the following inputs and expected outputs:

| Input       | Expected Output |
|-------------|-----------------|
| `"9074729"` | `True`          |
| `"9074728"` | `False`         |

**2.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs and expected outputs:

| Input           | Expected Output |
|-----------------|-----------------|
| `"IMO9074729"`  | `True`          |
| `"IMO9074728"`  | `False`         |
| `"IMO19074729"` | `False`         |
| `"INO9074729"`  | `False`         |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

**Sample Output**

Fig 1: Sample Output from Question 1(b)

```text
Enter the IMO number or q to quit: IMO9074729
Valid IMO number
Enter the IMO number or q to quit: IMO9074728
Not a valid IMO number
Enter the IMO number or q to quit: IMO19074729
Not a valid IMO number
Enter the IMO number or q to quit: INO9074729
Not a valid IMO number
Enter the IMO number or q to quit: q
```

### Answer 1.c

½ mark for each import (total 1½), 1 mark for each test function, 1½ marks for part (iii).

```python
import pytest
from as_2024_25_luhn_algorithm_validate_imo_number import is_valid_imo_number, is_correct_imo_check_digit

def test_is_correct_imo_check_digit():
    assert is_correct_imo_check_digit("9074729") == True

def test_is_correct_imo_check_digit_wrong_check_digit():
    assert is_correct_imo_check_digit("9074728") == False

def test_is_valid_imo_number():
    assert is_valid_imo_number("IMO9074729") == True

def test_is_valid_imo_number_wrong_checksum():
    assert is_valid_imo_number("IMO9074728") == False

def test_is_valid_imo_number_missing_letter():
    assert is_valid_imo_number("IM09074729") == False

def test_is_valid_imo_number_missing_digit():
    assert is_valid_imo_number("IMO907472") == False

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

> [!NOTE]
> The last two tests aren't the paper's, which asks for `"IMO19074729"` and `"INO9074729"`. Both of those return `False` too.

## Question 2

**[Total Marks: 20]**

### Question 2.a

**[8 Marks]**

For Part (a), you may only import `ascii_lowercase` from the `string` module and nothing else.

Letter Frequency Analysis involves determining the relative frequencies of the letters of the alphabet in written text. Write a Python function which takes a single string parameter representing the name of file containing text and returns a dictionary containing the lowercase letters as keys and the percentage frequencies of the letters in the text as values. See Figure 2.1 as an example.

### Answer 2.a

```python
def get_percent_letter_frequencies(filename):              # ½ mark
    with open(filename) as file_in:                         # ½ mark
        contents = file_in.read().lower()                   # 1 mark
        frequencies_dict = {letter: contents.count(letter)
                            for letter in ascii_lowercase}  # 2½ marks
    return {letter: 100 * frequencies_dict[letter] / sum(frequencies_dict.values())
            for letter in ascii_lowercase}                  # 3½ marks
```

> [!NOTE]
> As printed, the `return` line has `letter:` twice, which is a syntax error, so it's given once here. `sum(...)` is worked out again for every letter: work it out once, before the dictionary.

### Question 2.b

**[8 Marks]**

For Part (b), you may only import `sample` from the `random` module and nothing else.

The Homophonic Substitution Cipher uses frequency analysis to assign multiple ciphertext symbols to a single plaintext symbol based on their relative frequency. For example, using two-digit strings as the cipher symbols, the letter "a" with a frequency of 7 could randomly be enciphered as one of the seven digit pairs '07', '10', '31', '41', '49', '52', or '95'.

Write a Python function which takes a single dictionary parameter representing the percentage letter frequencies from Part (a) and returns a dictionary representing the cipher key, which associates each lowercase letter with a number of two-digit strings from '00' to '99' based on the relative frequencies. See Figure 2.2 as an example.

One approach to generating the cipher key dictionary is as follows:

- Create a list of the two-digit strings from '00' to '99' representing the digit pairs
- Create an empty dictionary representing the cipher key
- For each letter and frequency in the frequencies dictionary
  - Use `random.sample()` to randomly select a number of items from the digit pairs list and insert the letter and the list of sampled two-digit strings into the cipher key dictionary. When sampling, use the integer component of the frequency (i.e. round down), ensuring a minimum frequency of 1.
  - For each value in the list of sampled two-digit strings, remove the value from the digit pairs list

### Answer 2.b

```python
def create_homophonic_cipher_key(frequencies_dict):           # ½ mark
    digit_pairs = [f"{i:02}" for i in range(100)]             # 1 mark
    cipher_key = {}                                           # ½ mark
    for letter, freq in frequencies_dict.items():             # 1 mark
        cipher_key[letter] = sample(digit_pairs, max(1, int(freq)))  # 3 marks
        for val in cipher_key[letter]:                        # 1 mark
            digit_pairs.remove(val)                           # 1 mark
    return cipher_key                                         # ½ mark
```

### Question 2.c

**[4 Marks]**

For Part (c), you may only import `choice` from the `random` module and nothing else.

Write a Python function which takes a string parameter representing the plaintext to be enciphered and dictionary parameter containing the cipher key from Part (b), uses the Homophonic Substitution Cipher to encipher the plaintext and returns the resulting ciphertext string. See Figure 2.3 as an example. One approach is as follows:

- Initialise the ciphertext to an empty string
- For each character in the plaintext converted to lowercase
  - If the character is a lowercase letter
    - Randomly choose a value from the list of digit pairs associated with this letter, and add it and a space onto the ciphertext

**Sample Results**

Fig 2.1: The frequencies dictionary

| Key | Value               | Key | Value               |
|-----|---------------------|-----|---------------------|
| a   | 7.973072215422277   | n   | 6.543451652386781   |
| b   | 1.4165646674826602  | o   | 7.704610363117095   |
| c   | 2.435740514075887   | p   | 1.6009791921664627  |
| d   | 4.44798041615671    | q   | 0.17951856385148918 |
| e   | 12.512443900448796  | r   | 5.366789065687475   |
| f   | 1.9404324765401877  | s   | 5.908608731130151   |
| g   | 2.390044879640963   | t   | 9.923296613627091   |
| h   | 6.426764585883313   | u   | 3.23296613627091    |
| i   | 7.023255813953488   | v   | 0.7817217462260302  |
| j   | 0.18849449204406366 | w   | 2.398204814361485   |
| k   | 1.0493676050591596  | x   | 0.14361485108119135 |
| l   | 4.2350061199510405  | y   | 2.1028151774785804  |
| m   | 2.0089759281925743  | z   | 0.06527947776417789 |

Fig 2.2: The cipher key dictionary

| Key | Size | Value                                                               |
|-----|------|---------------------------------------------------------------------|
| a   | 7    | `['86', '85', '77', '24', '43', '17', '76']`                        |
| b   | 1    | `['79']`                                                            |
| c   | 2    | `['20', '48']`                                                      |
| d   | 4    | `['99', '73', '37', '98']`                                          |
| e   | 12   | `['11', '83', '22', '50', '30', '09', '94', '39', '51', '49', ...]` |
| f   | 1    | `['42']`                                                            |
| g   | 2    | `['96', '68']`                                                      |
| h   | 6    | `['45', '56', '23', '63', '36', '13']`                              |
| i   | 7    | `['47', '28', '53', '32', '38', '91', '89']`                        |
| j   | 1    | `['82']`                                                            |
| k   | 1    | `['87']`                                                            |
| l   | 4    | `['44', '01', '57', '06']`                                          |
| m   | 2    | `['58', '46']`                                                      |
| n   | 6    | `['14', '88', '71', '19', '59', '16']`                              |
| o   | 7    | `['27', '65', '26', '78', '97', '04', '80']`                        |
| p   | 1    | `['33']`                                                            |
| q   | 1    | `['12']`                                                            |
| r   | 5    | `['15', '35', '60', '10', '93']`                                    |
| s   | 5    | `['92', '54', '41', '02', '08']`                                    |
| t   | 9    | `['62', '75', '52', '25', '66', '31', '74', '84', '05']`            |
| u   | 3    | `['70', '00', '07']`                                                |
| v   | 1    | `['64']`                                                            |
| w   | 2    | `['72', '18']`                                                      |
| x   | 1    | `['40']`                                                            |
| y   | 2    | `['69', '21']`                                                      |
| z   | 1    | `['61']`                                                            |

Fig 2.3: The Homophonic Substitution Cipher - enciphering "Hello World" with the above cipher key

| Letter | List of digit pairs                                             | Choice | Ciphertext                      |
|--------|-----------------------------------------------------------------|--------|---------------------------------|
| h      | `['45','56','23','63','36','13']`                               | '56'   | '56'                            |
| e      | `['11','83','22','50','30','09','94','39','51','49','95','90']` | '11'   | '56 11'                         |
| l      | `['44','01','57','06']`                                         | '44'   | '56 11 44'                      |
| l      | `['44','01','57','06']`                                         | '06'   | '56 11 44 06'                   |
| o      | `['27','65','26','78','97','04','80']`                          | '65'   | '56 11 44 06 65'                |
| w      | `['72','18']`                                                   | '72'   | '56 11 44 06 65 72'             |
| o      | `['27','65','26','78','97','04','80']`                          | '04'   | '56 11 44 06 65 72 04'          |
| r      | `['15','35','60','10','93']`                                    | '60'   | '56 11 44 06 65 72 04 60'       |
| l      | `['44','01','57','06']`                                         | '01'   | '56 11 44 06 65 72 04 60 01'    |
| d      | `['99','73','37','98']`                                         | '99'   | '56 11 44 06 65 72 04 60 01 99' |

### Answer 2.c

```python
def homophonic_encrypt(plaintext, cipher_key):             # ½ mark
    encrypted = ""                                         # ½ mark
    for char in plaintext.lower():                         # ½ mark
        if char in cipher_key:                             # ½ mark
            encrypted += choice(cipher_key[char]) + " "    # 2 marks
    return encrypted                                       # ½ mark
```

## Question 3

**[Total Marks: 20]**

The "Ape Index" is the ratio of an individual's arm span relative to their height. It is believed that a higher Ape Index is useful in certain sports, such as rock climbing. The file `climbing.csv` is a comma-separated values file containing information on rock climbers. The following is an extract:

Fig 3.1: Excerpt of climbers.csv

| Age | Height | Arm Span |
|-----|--------|----------|
| 19  | 68     | 60       |
| 21  | 69     | 62       |
| 29  | 71     | 64       |
| 31  | 66     | 61       |
| 15  | 71     | 66       |

Each data line contains an individual's age in years, height in inches and arm span in inches.

Write a Python program to visualise the data, as follows:

### Question 3.a

**[2 Marks]**

**1.** Import `matplotlib.pyplot` as `plt`. You may not import any other modules or features.

**2.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

### Answer 3.a

```python
import matplotlib.pyplot as plt                       # ½ mark
try:                                                  # ½ mark
    with open("climbing.csv") as data_file:           # ½ mark
except FileNotFoundError:                             # ½ mark
    print("Unable to open the file climbing.csv")     # ½ mark
```

### Question 3.b

**[2 Marks]**

Create separate lists to store the climbers' ages, heights, arm spans and ape index values.

### Answer 3.b

```python
ages_list = []      # ½ mark each
heights_list = []
armspans_list = []
apeindex_list = []
```

### Question 3.c

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 3 components and assign to 3 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting and calculating as required; (you may assume that all values are in the correct format for converting).

### Answer 3.c

```python
        data_file.readline()                                  # ½ mark
        for line in data_file:                                # ½ mark
            try:                                              # ½ mark
                age, height, armspan = line.split(",")        # 1 mark
                ages_list.append(int(age))                    # ½ mark
                height = float(height)                        # ½ mark
                heights_list.append(height)                   # ½ mark
                armspan = float(armspan)                      # ½ mark
                armspans_list.append(armspan)                 # ½ mark
                apeindex_list.append(armspan / height)        # ½ mark
            except ValueError:                                # ½ mark
                print("Line is not in suitable format:", line)  # ½ mark
```

> [!NOTE]
> **Correction:** Part (a) is a syntax error on its own, because the `with` has no body. Part (c) goes inside it, and the lists from Part (b) go before it.
>
> The `climbing.csv` on Moodle (in Data Files) has a fourth column, `Age,Gender,Height,Arm Span`. On that file every line fails to split into 3, and nothing is plotted. To try it on that file, use `age, gender, height, armspan = line.split(",")`.

### Question 3.d

**[2 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 3 plots in a single column, with dimensions 10" x 30".

**2.** Display a suitable title for the overall figure.

### Answer 3.d

```python
fig, ax = plt.subplots(3, figsize=(10, 30))                    # 1½ marks
fig.suptitle("Visualisations of Rock Climber Data")            # ½ mark
```

### Question 3.e

**[9 Marks]**

Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A scatter plot of the climbers' arm spans versus their heights.
- A box plot of the climbers' ape index values.
- A histogram of the climbers' ages, using appropriate bins (intervals)

**Sample Output**

Fig 3-2: Sample Output from Part 3(e)

![Fig 3-2: Sample output from Part 3(e)](images/scrp09005-37758-exam-winter-2024-2025-m-d928527/p07-1.png)

### Answer 3.e

```python
# a scatter plot of arm span vs height                          3 marks
ax[0].set_title("Scatter Plot Arm Span vs Height")              # ½ mark
ax[0].set_ylabel("Arm Span")                                    # ½ mark
ax[0].set_xlabel("Height")                                      # ½ mark
ax[0].scatter(x=heights_list, y=armspans_list, s=5)             # 1½ marks

# Box plot of ape index                                         2 marks
ax[1].set_title("Box Plot of Ape Index")                        # ½ mark
ax[1].set_ylabel("Ape Index")                                   # ½ mark
ax[1].boxplot(apeindex_list)                                    # 1 mark

# a histogram of the climbers' ages                             4 marks
ax[2].set_title("Histogram of Ages")                            # ½ mark
ax[2].set_ylabel("Frequency")                                   # ½ mark
ax[2].set_xlabel("Age")                                         # ½ mark
bins = range(0, max(ages_list) + 10, 10)                        # 1 mark
ax[2].hist(ages_list, bins, ec="black")                         # 1½ marks
```

## Question 4

**[Total Marks: 20]**

For the programs in this question you may only import Python's `re` (regular expression) module.

### Question 4.a

**[6 Marks]**

A National Health Index (NHI) number consists of 7 characters: three uppercase letters, followed by two digits, followed by either two digits or two uppercase letters, e.g. ABC1234 or ABC12DE.

Write a Python program which repeatedly inputs values and uses a regular expression to determine and display whether or not it is the correct format for an NHI number.

### Answer 4.a

```python
import re                                                          # ½ mark
# keep going until the user wants to quit
while True:                                                        # ½ mark
    # input the NHI Number
    nhi_number = input("Enter the NHI Number or q to quit: ")      # ½ mark
    if nhi_number == "q":                                          # ½ mark
        break                                                      # ½ mark
    # Apply the regex to the NHI Number                              3 marks
    match = re.fullmatch("[A-Z]{3}\d{2}(\d{2}|[A-Z]{2})", nhi_number)
    # check it there's a match
    if match:  # match object not None                             # ½ mark
        print("Valid NHI Number")                                  # ½ mark
    else:                                                          # ½ mark
        print("Not a valid NHI Number")                            # ½ mark
```

> [!NOTE]
> The pattern needs to be a raw string, `r"..."`: `"\d"` in a plain string gives a `SyntaxWarning` in Python 3.12 and later.

### Question 4.b

**[7 Marks]**

The file `medical_charges.txt` contains information on charges for patients at a medical clinic. Each line of the file contains the following:

```text
Patient Name␣NHI Number␣Charge␣Region
e.g.  Professor Jonathan Frink␣HLN93AX␣16884.92␣Bay of Plenty
      Lenny Leonard␣WZX8060␣1725.55␣Manawatu-Whanganui
```

Patient Name contains letters and one or more spaces; Charge is a decimal number, with two digits to the right of the decimal point. The character ␣ indicates a space separating the components on the line.

Write a Python program which uses a regular expression and a dictionary to determine and display the NHI Number with the highest charge, and the corresponding charge, as follows:

- Create an empty dictionary to store each NHI Number and the associated charge
- Open the `medical_charges.txt` file
- For each line of the file:
  - Use a single regular expression to find the NHI Number and the charge in the line, and capture both of these values separately.
  - Insert the NHI Number and the charge into the dictionary.
- Determine and display the NHI Number with the highest charge, and the associated charge.

### Answer 4.b

```python
# Applied Scripting 2024-25
# Question 4(b) Patient with highest charge
import re                                                             # ½ mark
# Create an empty dictionary to store the NHI Numbers and salaries
patients_dict = {}                                                    # ½ mark
# Compile a regular expression to match the NHI Number and the charge
# and capture them separately                                           2 marks
regex = re.compile("([A-Z]{3}\d{2}(?:\d{2}|[A-Z]{2})) (\d+)")
# Open the Patients.txt file
with open('medical_charges.txt') as data_file:                        # ½ mark
    # For each line of the file
    for line in data_file:                                            # ½ mark
        # Apply the regular expression to the line.
        match = re.search(regex, line)                                # 1 mark
        # if there's a match
        if match:                                                     # ½ mark
            # Insert the NHI number and charge into the dictionary.     1 mark
            patients_dict[match.group(1)] = float(match.group(2))
# Determine and display the NHI Number with the highest charge          ½ mark
patient_id = max(patients_dict, key=patients_dict.get)
print(f"Patient with NHI Number {patient_id} had the highest charge {patients_dict[patient_id]:.2f}")  # ½ mark
```

> [!NOTE]
> **Correction:** `(\d+)` captures only the whole-number part of the charge, which is why the sample output shows `51194.00`. It finds the right patient for this file, but a charge like 100.99 would lose to 101.00. Capture the decimals too, with `(\d+(?:\.\d+)?)`. The module's `medical_charges.txt` has this patient's charge as `51194.55914`, five decimal places rather than two, so `(\d+\.\d{2})\b` would miss it. The tested version prints `51194.56`.

### Question 4.c

**[7 Marks]**

The Region in the `medical_charges.txt` file appears at the end of each line, starts with a Capital letter, contains letters, and possibly one or more spaces or a hyphen, e.g. Bay of Plenty or Manawatu-Whanganui.

Write a Python program which uses a regular expression and a dictionary to determine and display the Region associated with the highest number of patients in the file, and the corresponding number:

- Open the `medical_charges.txt` file
- Read in the entire contents of the file
- Use a regular expression to find every Region in the contents and capture them; this returns a list of the Regions.
- Determine the frequency of each Region in the list and assign the Region and its frequency to a dictionary.
- Display the Region associated with the highest frequency, and the corresponding frequency.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter the NHI Number or q to quit: HLN93AX
Valid NHI Number
Enter the NHI Number or q to quit: WZX8463
Valid NHI Number
Enter the NHI Number or q to quit: QWE58P9
Not a valid NHI Number
Enter the NHI Number or q to quit: QW589PE
Not a valid NHI Number
Enter the NHI Number or q to quit: SDF34H
Not a valid NHI Number
Enter the NHI Number or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Patient with NHI Number MGY5044 had the highest charge 51194.00
```

Fig 4-3: Sample Output from Part (c)

```text
Region Taranaki had most patients: 12
```

### Answer 4.c

```python
# Applied Scripting 2024-25
# Question 4(c) Region with most patients
import re                                                             # ½ mark
# dictionary to store the regions and their frequencies
frequencies = {}                                                      # ½ mark
# Open the file
with open("medical_charges.txt") as data_file:                        # ½ mark
    # read in the entire contents of the file
    contents = data_file.read()                                       # ½ mark
# Use a regular expression to find every region and capture it          3 marks
regions_list = re.findall("([A-Z][A-Za-z\s-]+)\n", contents)
# for each region in the list
for region in regions_list:                                           # ½ mark
    # either insert the region into the dictionary or increase it
    frequencies[region] = frequencies.get(region, 0) + 1              # 1 mark
# display the region with the most patients
max_region = max(frequencies, key=frequencies.get)                    # ½ mark
print(f"Region {max_region} had most patients: {frequencies[max_region]}")  # ½ mark
```

> [!NOTE]
> This gives the paper's answer (Taranaki, 12) from all 107 lines. Two weak spots:
>
> - `\s` includes the newline, so the pattern relies on backtracking to stop at the end of the line.
> - The last line is missed if the file doesn't end with a newline.
>
> `re.findall(r"\d ([A-Z][A-Za-z -]*[A-Za-z])[ \t]*$", contents, re.MULTILINE)` avoids both.

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
