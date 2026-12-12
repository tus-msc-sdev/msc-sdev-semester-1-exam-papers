# SCRP09005 Applied Scripting: Summer Examinations 2024/2025

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] SCRP09005-37759_Exam_Summer_2024_2025][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|--------------------------------------------------------|--------------------|---------------------|
| **Author**  | molloyda                                               |                    |                     |
| **Created** | Mar 21, 2025 - 08:34:08                                |                    |                     |
|             |                                                        |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2024-2025-applied-scripting-scrp09005-summer-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-applied-scripting-scrp09005-summer-paper.md>

---

## Exam Paper Details

**Technological University of the Shannon - Midlands Midwest**
**Summer Examinations 2024/2025**

|                  |                                                      |
|------------------|------------------------------------------------------|
| **Module**       | SCRP09005-37759 - Applied Scripting                  |
| **Time allowed** | 2 Hours                                              |
| **Instructions** | Answer 3 questions. All questions carry equal marks. |

> [!NOTE]
> Worked answers: [the official solutions](2024-2025-applied-scripting-scrp09005-summer-solution.md), with corrections, and tested code in [../python/2024-2025-applied-scripting-scrp09005-summer-solution.py](../python/2024-2025-applied-scripting-scrp09005-summer-solution.py).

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

### Question 2.b

**[6 Marks]**

When encrypting a plaintext message, the alphabet used at each point depends on a key sequence which is based on a chosen keyword repeated until it matches the length of the plaintext. See Figure 2.3.

Write a Python function which takes two string parameters, representing a plaintext message and a keyword, and generates and returns a string representing the key sequence, as follows:

- Convert the keyword to uppercase
- Calculate the number of repeats as the integer part of the plaintext length divided by the keyword length
- Calculate the number of letters remaining as the plaintext length modulo the keyword length
- Generate the key sequence as the keyword repeated and an appropriate slice of the keyword to fill the remaining characters
- Return the key sequence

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

### Question 3.b

**[5 Marks]**

Read in the first line of the file containing the column headings. For the other lines in the file:

- Split the line into 6 components and assign to 6 variables; use exception handling to display a suitable message if the line is not in the correct format to split.
- Update the corresponding data structures, converting and calculating as required; (you may assume that all values are in the correct format for converting).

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

## Question 4

**[Total Marks: 20]**

For this question you may assume that Python's `re` (regular expression) module has been imported. You may not import anything else.

### Question 4.a

**[4 Marks]**

A web developer uses the following filename convention: `x.y` where

- x consists of letters, numbers, underscores and hyphens (dashes) -
- y consists only of letters, with a maximum of 4 permitted.

Write a Python program which repeatedly inputs filenames and uses a regular expression to determine and display whether or not it is valid according to the above convention.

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

## Appendices

Pages 9-16 of the paper are the module's standard reference appendices: string methods and functions, the `string` module, `random`, list/dict methods, `datetime`, Matplotlib, and regular expressions with the `re` module. The current copy is the [Applied Scripting exam appendix](2026-2027-applied-scripting-scrp09005-exam-appendix.md).
