# SCRP09005 Applied Scripting: Summer Examinations 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37759_Solutions_Summer_2024_2025][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|-------------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                                    |                    |                     |
| **Created** | Feb 17, 2025 - 19:35:53                                     |                    |                     |
|             |                                                             |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2024-2025-applied-scripting-scrp09005-summer-solution.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-applied-scripting-scrp09005-summer-solution.md>

---

> [!NOTE]
> The answers are the examiners' official solutions as printed, under each question, with corrections and study notes added where the official code is wrong or doesn't run.
> Tested, corrected versions: [../python/2024-2025-applied-scripting-scrp09005-summer-solution.py](../python/2024-2025-applied-scripting-scrp09005-summer-solution.py).
> The paper on its own: [188-scrp09005-37759-exam-summer-2024-2025](2024-2025-applied-scripting-scrp09005-summer-paper.md).

> [!TIP]
> The code below is the official solution as printed, indentation restored, with its marking scheme. Where it doesn't run or gives the wrong answer, a **Correction** follows it. Corrected, tested versions of every answer are in [../python/2024-2025-applied-scripting-scrp09005-summer-solution.py](../python/2024-2025-applied-scripting-scrp09005-summer-solution.py). They reproduce the paper's sample outputs from the module's own `net_data.csv` and `access.log`.

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Summer Examinations 2024/2025**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37759 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[10 Marks]**

International Standard Book Number (ISBN-10) is a 10-character identifier for books, which consists of 9 digits followed by a check character, which is either a digit or the letter 'X' (representing 10).

The integrity of an ISBN-10 can be verified using its check digit. This is done by multiplying each of the first 9 digits by a factor of 10 to 2 corresponding to their position from left to right. The results are added together and the total is divided by 11. The remainder modulo 11 is then subtracted from 11 to get the check character. If the result is 10, the check character is 'X'. If the result is 11, the check character is 0. (See Figure 1 for a worked example.)

For part (a), you may not import any modules, functions or features.

**1.** Write a Python function which takes a single string parameter representing the first nine digits of an ISBN-10 and returns a string representing the calculated check character. Include a suitable documentation string for this function.

**2.** Write a Python function which takes a single string parameter representing an ISBN-10 and returns a boolean value indicating whether or not it is a valid ISBN-10, according to the above definition. Include a suitable documentation string for this function.

### Answer 1.a

**Part (i), 5 marks:** ½ mark for the function header, 1½ marks for the documentation string (9 x 1/6), 2½ marks for the function body.

```python
def calc_isbn_check_digit(isbn_digits):
    """
    Calculate the ISBN check digit

    Parameters
    ----------
    isbn_digits : str
        The first 9 digits of the ISBN.

    Returns
    -------
    str
        The calculated check digit.
    """
    total = 0
    for i in range(len(isbn_digits)):
        # Multiply the digit by its weighting and add to total
        total += int(isbn_digits[i]) * (10 - i)
    # Calculate the remainder after dividing by 11
    remainder = total % 11
    # determine the check digit
    check_digit = 11 - remainder
    if check_digit == 10:
        return 'X'
    else:
        return str(check_digit % 11)
```

**Part (ii), 5 marks:** ½ mark for the function header, 1½ marks for the documentation string (9 x 1/6), 2½ marks for the function body.

```python
def is_valid_isbn(isbn):
    """
    Check if a ISBN is valid

    Parameters
    ----------
    isbn : str
        A ISBN.

    Returns
    -------
    bool
        True if the ISBN is valid, False otherwise.
    """
    return len(isbn) == 10 and isbn[:9].isdigit() and \
        (isbn[-1].isdigit() or isbn[-1] == "X") and \
        calc_isbn_check_digit(isbn[:9]) == isbn[-1]
```

### Question 1.b

**[8 Marks]**

For Part (c) you may only import pytest and the functions from Part (a), and nothing else. *(As printed: this is Part (b).)*

**1.** Write PyTest unit tests for the function in Part (a)(i), with the following inputs and expected outputs:

| Input         | Expected Output |
|---------------|-----------------|
| `"030640615"` | `'2'`           |
| `"567725696"` | `'X'`           |
| `"134524298"` | `'0'`           |

**2.** Write PyTest unit tests for the function in Part (a)(ii), with the following inputs and expected outputs:

| Input           | Expected Output |
|-----------------|-----------------|
| `"0306406152"`  | `True`          |
| `"10306406152"` | `False`         |
| `"567725696Y"`  | `False`         |

**3.** Include code which runs the unit tests from parts (c)(i) and (c)(ii) with verbosity enabled.

### Answer 1.b

½ mark for each import (total 1), 1½ marks for the first test function, 1 for each other test function, 1½ marks for part (iii).

```python
import pytest
from c1_isbn_checksum_validation import calc_isbn_check_digit, is_valid_isbn

def test_calc_isbn_check_digit():
    assert calc_isbn_check_digit("030640615") == '2'
    assert calc_isbn_check_digit("567725696") == 'X'
    assert calc_isbn_check_digit("134524298") == '0'

def test_is_valid_isbn_correct_all_digits():
    assert is_valid_isbn("0306406152") == True

def test_is_valid_isbn_extra_digit():
    assert is_valid_isbn("03064061527") == False

def test_is_valid_isbn_wrong_letter():
    assert is_valid_isbn("567725696T") == False

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

> [!NOTE]
> The last two tests use different inputs from the paper's table, which has `"10306406152"` and `"567725696Y"`. Both pass either way.

### Question 1.c

**[2 Marks]**

For Part (c) you may only import `perf_counter` from the `time` module, and nothing else.

Write a Python program which uses `perf_counter()` to measure and display the execution time of the function from part (a)(i).

**Fig 1: Example of the ISBN-10 Check Character Calculation** - valid, but fictitious ISBN-10: `0306406152`

| Value | Position | Weighting           | Result      |
|-------|----------|---------------------|-------------|
| 0     | 1        | 10                  | 0 * 10 = 10 |
| 3     | 2        | 9                   | 3 * 9 = 27  |
| 0     | 3        | 8                   | 0 * 8 = 0   |
| 6     | 4        | 7                   | 6 * 7 = 42  |
| 4     | 5        | 6                   | 4 * 6 = 24  |
| 0     | 6        | 5                   | 0 * 5 = 0   |
| 6     | 7        | 4                   | 4 * 6 = 24  |
| 1     | 8        | 3                   | 1 * 3 = 3   |
| 5     | 9        | 2                   | 5 * 2 = 10  |
|       |          | **Total**           | 130         |
|       |          | **Mod 11**          | 9           |
|       |          | **Take from 11**    | 2           |
|       |          | **Check character** | '2'         |

> [!NOTE]
> As printed, the first row says 0 * 10 = 10 (it's 0) and row 7 says 4 * 6 (it's 6 * 4). The total, 130, is right.

### Answer 1.c

```python
from time import perf_counter

start = perf_counter()
calc_ppsn_check_letter("030640615")
end = perf_counter()
print(f"Time taken: {end-start}")
```

> [!NOTE]
> **Correction:** `calc_ppsn_check_letter` is a different exam's function. This one times `calc_isbn_check_digit("030640615")`.

## Question 2

**[Total Marks: 20]**

The Vigenère Cipher is a polyalphabetic substitution cipher where each letter of the plaintext is encoded with a different Caesar Cipher.

You may only import `ascii_uppercase` from the `string` module and nothing else.

### Question 2.a

**[7 Marks]**

The Vigenère Cipher uses a table which consists of the alphabet written out 26 times, with each alphabet shifted cyclically to the left compared to the previous alphabet, corresponding to the 26 possible Caesar Ciphers. See Figure 2.1.

Write a function that generates a Vigenère Table and returns it as a dictionary of strings, as follows:

- Create an empty dictionary
- For each index i from 0 to 25
  - Create a shifted alphabet consisting of a slice of the uppercase alphabet from index i to the end, joined with a slice of the uppercase alphabet from the beginning to index i
  - Insert into the dictionary a key-value pair consisting of the uppercase letter at index i and the shifted alphabet
- Return the dictionary

### Answer 2.a

```python
from string import ascii_uppercase

def create_vigenere_table():
    table = {}
    for i in range(len(alphabet)):
        shifted_alphabet = ascii_uppercase[i:] + ascii_uppercase[:i]
        table[alphabet[i]] = shifted_alphabet
    return table
```

> [!NOTE]
> **Correction:** `alphabet` is never defined, so this raises `NameError`. It should be `ascii_uppercase` in both places.

### Question 2.b

**[6 Marks]**

When encrypting a plaintext message, the alphabet used at each point depends on a key sequence which is based on a chosen keyword repeated until it matches the length of the plaintext. See Figure 2.3.

Write a Python function which takes two string parameters, representing a plaintext message and a keyword, and generates and returns a string representing the key sequence, as follows:

- Convert the keyword to uppercase
- Calculate the number of repeats as the integer part of the plaintext length divided by the keyword length
- Calculate the number of letters remaining as the plaintext length modulo the keyword length
- Generate the key sequence as the keyword repeated and an appropriate slice of the keyword to fill the remaining characters
- Return the key sequence

### Answer 2.b

```python
def generate_key_sequence(message, keyword):
    keyword = keyword.upper()
    repeats = int(len(message) / len(keyword))
    remainder = len(message) % len(keyword)
    key_sequence = keyword * repeats + keyword[:remainder]
    return key_sequence
```

### Question 2.c

**[7 Marks]**

Write a Python function which takes three parameters representing a plaintext message, a key sequence, and the dictionary containing the Vigenère Table, enciphers the plaintext and returns the resulting ciphertext message, as follows (see Figure 2.4):

- Create an empty string representing the ciphertext and convert the plaintext to uppercase
- For each index i in the length of the plaintext
  - Get the letter at index i of the plaintext
  - Get the position of the current letter in the uppercase alphabet
  - Get the table row (alphabet string) from the Vigenère Table corresponding to the letter at index i of the key sequence
  - Get the corresponding letter in the table row and add it on to the ciphertext
- Return the ciphertext

Fig 2.1: Vigenère Table

| Key / plaintext | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   |
|-----------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| A               | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   |
| B               | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   |
| C               | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   |
| D               | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   |
| E               | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   |
| F               | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   |
| G               | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   |
| H               | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   |
| I               | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   |
| J               | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   |
| K               | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   |
| L               | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   |
| M               | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   |
| N               | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   |
| O               | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   |
| P               | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   |
| Q               | Q   | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   |
| R               | R   | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   |
| S               | S   | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   |
| T               | T   | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   |
| U               | U   | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   |
| V               | V   | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   |
| W               | W   | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   |
| X               | X   | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   |
| Y               | Y   | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   |
| Z               | Z   | A   | B   | C   | D   | E   | F   | G   | H   | I   | J   | K   | L   | M   | N   | O   | P   | Q   | R   | S   | T   | U   | V   | W   | X   | Y   |

Fig 2.2: Excerpt of dictionary representing the Vigenère Table

| Key | Type | Size | Value                      |
|-----|------|------|----------------------------|
| A   | str  | 26   | ABCDEFGHIJKLMNOPQRSTUVWXYZ |
| B   | str  | 26   | BCDEFGHIJKLMNOPQRSTUVWXYZA |
| C   | str  | 26   | CDEFGHIJKLMNOPQRSTUVWXYZAB |
| D   | str  | 26   | DEFGHIJKLMNOPQRSTUVWXYZABC |
| E   | str  | 26   | EFGHIJKLMNOPQRSTUVWXYZABCD |
| F   | str  | 26   | FGHIJKLMNOPQRSTUVWXYZABCDE |
| G   | str  | 26   | GHIJKLMNOPQRSTUVWXYZABCDEF |
| H   | str  | 26   | HIJKLMNOPQRSTUVWXYZABCDEFG |

Fig 2.3: Generating the Key Sequence

```text
Plaintext message: LoveConquersHate (length = 16)
Keyword: PEACE (length = 5)
Number of repeats: int(16 / 5) = 3
Number of remaining letters: 16 mod 5 = 1
```

| 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  | 13  | 14  | 15    |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-------|
| L   | o   | v   | e   | C   | o   | n   | q   | u   | e   | r   | s   | H   | a   | t   | e     |
| P   | E   | A   | C   | E   | P   | E   | A   | C   | E   | P   | E   | A   | C   | E   | **P** |

Fig 2.4: Enciphering the first two letters of the plaintext

```text
Enciphering LO
index 0, letter in plaintext 'L', letter in key sequence 'P'
index of 'L' in ascii_uppercase is 11
row 'P' in Vigenere Table gives "PQRSTUVWXYZABCDEFGHIJKLMNO"
enciphered letter is at index 11 of row 'P', which is 'A'

index 1, letter in plaintext 'O', letter in key sequence 'E'
index of 'O' in ascii_uppercase is 14
row 'E' in Vigenere Table gives "EFGHIJKLMNOPQRSTUVWXYZABCD"
enciphered letter is at index 14 of row 'E', which is 'S'
```

### Answer 2.c

```python
def encrypt_message(plaintext, key_sequence, vigenere_table):
    plaintext = plaintext.upper()
    ciphertext = ""
    for i in range(len(plaintext)):
        char = plaintext[i]
        row = vigenere_table[key_sequence[i]]
        index = ascii_uppercase.index(char)
        encrypted_char = row[index]
        ciphertext += encrypted_char
    return ciphertext
```

> [!NOTE]
> The marks printed here (6, 6, 8) differ from the paper's (7, 6, 7). With the corrected table, `LoveConquersHate` and the keyword `PEACE` encipher to `ASVGGDRQWIGWHCXT`, which starts "AS" as Figure 2.4 shows.

## Question 3

**[Total Marks: 20]**

The Westermo network traffic dataset contains labeled network traffic data for analyzing and detecting various types of network intrusions and malicious activities. The file `net_data.csv` is a comma-separated values file containing a subset of the data set over a 10 minute period. The following is an extract:

Fig 3.1: Excerpt of net_data.csv

| Minute | Protocol | Duration | sPackets | rPackets | Type   |
|--------|----------|----------|----------|----------|--------|
| 0      | ARP      | 0.000003 | 3        | 0        | Normal |
| 0      | LLDP     | 0.000001 | 1        | 0        | Normal |
| 0      | IPV4-TCP | 0.47865  | 40       | 30       | Normal |
| 0      | IPV4-TCP | 0.499777 | 16       | 22       | Normal |
| 0      | IPV4-TCP | 0.499604 | 10       | 20       | Normal |
| 0      | IPV4-2   | 0.002299 | 4        | 0        | Normal |

Each line of the file is associated with a specific network event. The column headings are explained in Figure 3.2.

Write a Python program to visualise the data, as follows. You may assume that `matplotlib.pyplot` has been imported as `plt`. You may not import anything else.

### Question 3.a

**[3 Marks]**

**1.** Open the file for reading; use exception handling to deal with the situation where the file cannot be found.

**2.** Create the following data structures:

- A dictionary to store the number of network events per minute.
- Lists to store the values of the Duration, sPackets and rPackets columns.
- Dictionaries to store the frequencies of the values in the Protocol and Type columns.

Figure 3.3 provides a table showing sample data for the data structures.

### Answer 3.a

```python
events_dict = dict()      # line
duration_list = list()    # hist
protocol_dict = dict()    # bar
sPackets_list = list()    # box and scatter
rPackets_list = list()
event_type_dict = dict()  # pie

try:
    with open("net_data.csv") as data_file:
except FileNotFoundError:
    print("Unable to open file net_data.csv")
```

### Question 3.b

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 6 components and assign to 6 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting and calculating as required; (you may assume that all values are in the correct format for converting).

### Answer 3.b

```python
        _ = data_file.readline()  # read the header row
        for line in data_file:
            try:
                minute, protocol, duration, sPackets, rPackets, event_type = line.strip().split(",")
                events_dict[minute] = events_dict.get(minute, 0) + 1
                duration_list.append(float(duration))
                sPackets_list.append(float(sPackets))
                rPackets_list.append(float(rPackets))
                protocol_dict[protocol] = protocol_dict.get(protocol, 0) + 1
                event_type_dict[event_type] = event_type_dict.get(event_type, 0) + 1
            except ValueError:
                print(f"Unable to split {line.strip()}, skipping")
```

> [!NOTE]
> **Correction:** Part (a) on its own is a syntax error, because a `with` needs a body. Part (b) goes inside it, indented as shown here.

### Question 3.c

**[12 Marks]**

**1.** Using the object-oriented syntax for matplotlib, create a figure and an axes which will contain 6 visualisations in 2 rows and 3 columns, with dimensions 15" x 12".

**2.** Display a suitable title for the overall figure.

**3.** Create the following visualisations, with appropriate titles and labels, and display them in the same figure:

- A line plot showing the number of network events each minute.
- A histogram of the event durations, using appropriate bins (intervals).
- A pie chart of the frequencies of the event types, displaying the percentage frequencies.
- A bar chart of the frequencies of the protocol values.
- Box plots of the numbers of packets sent and received, displaying the mean lines.
- A scatter plot of the number of packets received versus the number of packets sent, with the plot marker size set to 2.

Fig 3-2: Explanations of the Column Headings

| Column   | Meaning                                                            |
|----------|--------------------------------------------------------------------|
| Minute   | The minute number associated with the event, from 0 to 9.          |
| Protocol | The network protocol associated with the event, e.g. ARP, IPv4-TCP |
| Duration | The duration of the event in seconds.                              |
| sPackets | The number of packets sent during the event.                       |
| rPackets | The number of packets received during the event.                   |
| Type     | The Event Type, e.g. BAD-SSH, GOOD-SSH, Normal.                    |

Fig 3-3: Sample data in the data structures

| Name            | Type | Size | Value                                    |
|-----------------|------|------|------------------------------------------|
| duration_list   | list | 3989 | `[3e-06, 1e-06, 0.47865, 0.499777, ...`  |
| event_type_dict | dict | 6    | `{'Normal':1296, 'BAD-MITM':213, ...`    |
| events_dict     | dict | 10   | `{'0':359, '1':365, '2':457, '3':4 ...`  |
| protocol_dict   | dict | 5    | `{'ARP':323, 'LLDP':59, 'IPV4-TCP': ...` |
| rPackets_list   | list | 3989 | `[0.0, 0.0, 30.0, 22.0, 20.0, 0.0, ...`  |
| sPackets_list   | list | 3989 | `[3.0, 1.0, 40.0, 16.0, 10.0, 4.0, ...`  |

Fig 3-4: Sample Output from Part 3(c)

![Fig 3-4: Sample output from Part 3(c)](images/scrp09005-37759-exam-summer-2024-2025-m-d928527/p07-2.png)

### Answer 3.c

```python
fig, ax = plt.subplots(2, 3, figsize=(15, 12))
fig.suptitle("Network Data")

ax[0,0].set_title("Events")
ax[0,0].set_xlabel("Minute")
ax[0,0].set_ylabel("Number of Events")
ax[0,0].set_xticks(range(0, 10))
ax[0,0].plot(events_dict.values())

bins = [i/10 for i in range(6)]
ax[0,1].set_title("Event Duration")
ax[0,1].set_xlabel("Time in Seconds")
ax[0,1].set_ylabel("Frequency")
ax[0,1].set_xticks(bins)
ax[0,1].hist(duration_list, bins, edgecolor="black")

ax[0,2].set_title("Event Type")
ax[0,2].pie(event_type_dict.values(), labels=event_type_dict.keys(), autopct="%.f%%")

ax[1,0].set_title("Protocols")
ax[1,0].set_ylabel("Frequency")
ax[1,0].set_xlabel("Protocol")
ax[1,0].bar(protocol_dict.keys(), protocol_dict.values())

ax[1,1].set_title("Packets: Box Plots")
ax[1,1].set_ylabel("Number of Packets")
ax[1,1].boxplot([sPackets_list, rPackets_list], labels=["Sent", "Received"], showmeans=True, meanline=True)

ax[1,2].set_title("Packets: Scatter Plot")
ax[1,2].set_xlabel("Sent")
ax[1,2].set_ylabel("Received")
ax[1,2].scatter(x=sPackets_list, y=rPackets_list, s=2)
ax[1,2].set_title("Events")
ax[1,2].set_xlabel("Minute")
ax[1,2].set_ylabel("Number of Events")
ax[1,2].set_xticks(range(0, 10))
ax[1,2].plot(events_dict.values())
```

> [!NOTE]
> **Corrections:**
>
> - The last five lines copy the line plot into the scatter plot's axes. They replace its title and labels and draw the events line over the scatter. Delete them.
> - Newer Matplotlib (3.9 and later) calls `boxplot`'s `labels=` keyword `tick_labels=`, as the appendix does. `labels=` gives a deprecation warning.

## Question 4

**[Total Marks: 20]**

For this question you may assume that Python's `re` (regular expression) module has been imported. You may not import anything else.

### Question 4.a

**[4 Marks]**

A web developer uses the following filename convention: `x.y` where

- x consists of letters, numbers, underscores and hyphens (dashes) -
- y consists only of letters, with a maximum of 4 permitted.

Write a Python program which repeatedly inputs filenames and uses a regular expression to determine and display whether or not it is valid according to the above convention.

### Answer 4.a

```python
# keep going until the user wants to quit
while True:
    # input the Filename
    filename = input("Enter the filename or q to quit: ")
    if filename == "q":
        break
    # Apply the regex to the Filename
    if re.fullmatch(r"[\w-]+\.[A-Za-z]{,4}", filename):  # if there's a match
        print("Valid Filename")
    else:
        print("Not a valid Filename")
```

> [!NOTE]
> **Correction:** `{,4}` allows no letters at all, so `index.` counts as valid. `{1,4}` needs at least one.

### Question 4.b

**[16 Marks]**

The file `access.log` is a web server log file containing information on client requests. Each line of the file corresponds to a single request, and includes the following information:

```text
...␣Filename␣Status␣Amount␣...
e.g.  ...␣index.php␣200␣9873␣...
      ...␣local.xml␣404␣223␣...
```

Status is a three-digit Status code; Amount is the amount transferred in bytes (an integer). The character ␣ indicates a space separating the components on the line.

**1.** Write a Python program which uses a regular expression and a dictionary to determine and display the Filename with the highest amount transferred in a single request, and the corresponding amount, as follows:

- Create an empty dictionary to store each Filename and the associated amount
- Compile a single regular expression to represent the Filename, the Status code and the Amount, separated by a single space, and capture the Filename and Amount separately.
- Open the `access.log` file
- For each line of the file:
  - Apply the compiled regular expression to the current line, and store the result.
  - If the result contains a match, insert the Filename and the Amount into the dictionary.
- Determine and display the Filename with the highest amount transferred, and the associated amount.

**2.** Write a Python program which uses a regular expression and a dictionary to determine and display the frequencies of the Status codes in the file, as follows:

- Open the `access.log` file
- Read in the entire contents of the file
- Use a regular expression to find every Status code (after the filename) in the contents and capture them; this returns a list of the Status codes.
- Determine the frequency of each Status code in the list and assign the Status code and its frequency to a dictionary.
- Display each Status code and the corresponding frequency, sorted in order by Status code.

**Sample Outputs**

Fig 4-1: Sample Output from Part (a)

```text
Enter the filename or q to quit: index.html
Valid Filename
Enter the filename or q to quit: favicon.ico
Valid Filename
Enter the filename or q to quit: flask_web_app100.py
Valid Filename
Enter the filename or q to quit: home page.htm
Not a valid Filename
Enter the filename or q to quit: index
Not a valid Filename
Enter the filename or q to quit: $special.png
Not a valid Filename
Enter the filename or q to quit: q
```

Fig 4-2: Sample Output from Part (b)

```text
Filename error.log had the highest amount transferred 1184289 (bytes)
```

Fig 4-3: Sample Output from Part (c)

```text
Code Frequency
200      1907
206       455
301         1
303         7
404        66
500         1
```

### Answer 4.b

**1.** `[8 marks]`

```python
# Create an empty dictionary to store the Filenames and amounts
files_dict = {}
# Compile a regular expression to match the Filename, status code and the amount
# and capture the filenames and amounts separately
regex = re.compile(r"([\w-]+\.[A-Za-z]{,4}) \d{3} (\d+)")
# Open the Patients.txt file
with open('access.log') as data_file:
    # For each line of the file
    for line in data_file:
        # Apply the regular expression to the line.
        result = re.search(regex, line)
        # if there's a match
        if result:
            # Insert the Filename and the amount into the dictionary.
            files_dict[result.group(1)] = float(result.group(2))
    # Determine and display the Filename with the highest amount
    filename = max(files_dict, key=files_dict.get)
    print(f"Filename {filename} had the highest amount transferred {files_dict[filename]:.0f} (bytes)")
```

**2.** `[8 marks]`

```python
# dictionary to store the status codes and their frequencies
frequencies = {}
# Open the file
with open("access.log") as data_file:
    # read in the entire contents of the file
    contents = data_file.read()
    # Use a regular expression to find every status_code and capture it
    status_codes_list = re.findall(r"[\w-]+\.[A-Za-z]{,4} (\d{3})", contents)
    # for each status_code in the list
    for status_code in status_codes_list:
        # either insert the status_code into the dictionary or increase it by 1
        frequencies[status_code] = frequencies.get(status_code, 0) + 1
    # display status_codes and their frequencies, sorted in order by Status code
    print("Code", "Frequency")
    for status_code in sorted(frequencies):
        print(f"{str(status_code):6} {frequencies[status_code]:>6}")
```

> [!NOTE]
> Both parts give the paper's outputs (error.log, 1184289 bytes; 200: 1907 ... 500: 1). The amount is an integer, so `int()` is a better fit than `float()` with `:.0f`.

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
