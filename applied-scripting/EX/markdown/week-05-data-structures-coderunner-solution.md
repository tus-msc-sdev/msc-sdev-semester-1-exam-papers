# Data structures · CodeRunner: Solution

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md)

| File     | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |
|----------|---------------------------|--------------------------|---------------------|
| **Copy** | Solution / saved review   |                          |                     |

[md]: https://the-moodler.github.io/assets/v/latest/file-icons/m/md-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png
[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png
[py]: https://the-moodler.github.io/assets/v/latest/file-icons/p/py-16.png
[java]: https://the-moodler.github.io/assets/v/latest/file-icons/j/java-16.png
[ipynb]: https://the-moodler.github.io/assets/v/latest/file-icons/i/ipynb-16.png
[csv]: https://the-moodler.github.io/assets/v/latest/file-icons/c/csv-16.png
[txt]: https://the-moodler.github.io/assets/v/latest/file-icons/t/txt-16.png
[docx]: https://the-moodler.github.io/assets/v/latest/file-icons/d/docx-16.png
[zip]: https://the-moodler.github.io/assets/v/latest/file-icons/z/zip-16.png
[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png

[q-link]: <week-05-data-structures-coderunner-paper.md>
[s-link]: <week-05-data-structures-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928448>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

Write a program which uses a list to analyse a student's marks.

The program should:

- Create an empty list for the marks
- Repeat while the length of the list is less than 6:
  - Input the mark as an integer
  - If the mark is between 0 and 100, inclusive:
    - Add the mark to the list
  - Otherwise:
    - Display the message "Invalid mark"
- Display the number of valid marks (the number of values in the list)
- Display the average mark to the nearest integer
- Display the highest mark
- Display the lowest mark

For example:

| Test                                                 | Input | Result                |
|------------------------------------------------------|-------|-----------------------|
| `# All valid marks`                                  | `67`  | `Enter the mark: 67`  |
|                                                      | `80`  | `Enter the mark: 80`  |
|                                                      | `59`  | `Enter the mark: 59`  |
|                                                      | `75`  | `Enter the mark: 75`  |
|                                                      | `78`  | `Enter the mark: 78`  |
|                                                      | `90`  | `Enter the mark: 90`  |
|                                                      |       | `Number of marks: 6`  |
|                                                      |       | `Average mark: 75`    |
|                                                      |       | `Highest mark: 90`    |
|                                                      |       | `Lowest mark: 59`     |
| `# Includes invalid marks which will be pointed out` | `87`  | `Enter the mark: 87`  |
|                                                      | `110` | `Enter the mark: 110` |
|                                                      | `100` | `Invalid mark: 110`   |
|                                                      | `98`  | `Enter the mark: 100` |
|                                                      | `89`  | `Enter the mark: 98`  |
|                                                      | `-50` | `Enter the mark: 89`  |
|                                                      | `75`  | `Enter the mark: -50` |
|                                                      | `0`   | `Invalid mark: -50`   |
|                                                      |       | `Enter the mark: 75`  |
|                                                      |       | `Enter the mark: 0`   |
|                                                      |       | `Number of marks: 6`  |
|                                                      |       | `Average mark: 75`    |
|                                                      |       | `Highest mark: 100`   |
|                                                      |       | `Lowest mark: 0`      |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 1

```py
"""Analyse six valid student marks."""

TOTAL_MARKS = 6
MIN_MARK = 0
MAX_MARK = 100


def main():
    """Main Method"""
    marks = []

    while len(marks) < TOTAL_MARKS:
        mark = int(input("Enter the mark: "))

        if MIN_MARK <= mark <= MAX_MARK:
            marks.append(mark)
        else:
            print(f"Invalid mark: {mark}")

    print(f"Number of marks: {len(marks)}")
    print(f"Average mark: {sum(marks) / len(marks):.0f}")
    print(f"Highest mark: {max(marks)}")
    print(f"Lowest mark: {min(marks)}")


if __name__ == "__main__":
    main()
```

---

### Question 2

“Lotto” is the main national lottery game, where you pick six numbers from 1–47 and try to match the numbers drawn. A *Quick Pick* is when the lottery system chooses your numbers for you at random, instead of you selecting them yourself.

Write a program which inputs a single string representing the numbers of a lotto quick pick, separated by spaces, and verifies that it is a *valid* quick pick, based on the following:

1. There are 6 numbers.
2. The minimum number is ≥ 1.
3. The maximum number is ≤ 47.
4. The numbers are unique. Hint: Use `len(set(numbers)) == 6`
5. The numbers are sorted in order. Hint: Use `numbers == sorted(numbers)`

To create a list from the string input, you can use a list comprehension, for example:

`numbers_list = [ int(i) for i in values_string.split() ]`

Your program should use decision making (if-else) to determine whether or not the quickpick is valid and then display an appropriate message. You may use nested-ifs or the **and** conditional operator or a combination.

For example:

| Test                                             | Input                       | Result                                                             |
|--------------------------------------------------|-----------------------------|--------------------------------------------------------------------|
| `# Valid quickpick`                              | `4  12  14  16  19  34`     | `Enter the numbers separated by spaces: 4  12  14  16  19  34`     |
|                                                  |                             | `Valid Quickpick`                                                  |
| `# Too few numbers`                              | `7  25  28  31  33`         | `Enter the numbers separated by spaces: 7  25  28  31  33`         |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Too many numbers`                             | `1  16  24  28  31  36  38` | `Enter the numbers separated by spaces: 1  16  24  28  31  36  38` |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Invalid number 0`                             | `0  16  17  20  28  45`     | `Enter the numbers separated by spaces: 0  16  17  20  28  45`     |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Invalid number 48`                            | `8  16  17  20  28  48`     | `Enter the numbers separated by spaces: 8  16  17  20  28  48`     |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Contains a duplicate`                         | `8  16  17  20  20  47`     | `Enter the numbers separated by spaces: 8  16  17  20  20  47`     |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Contains a duplicate, but 6 distinct numbers` | `8  16  17  20  20  32 47`  | `Enter the numbers separated by spaces: 8  16  17  20  20  32 47`  |
|                                                  |                             | `Not a valid Quickpick`                                            |
| `# Not sorted`                                   | `9  27  26  12  11  18`     | `Enter the numbers separated by spaces: 9  27  26  12  11  18`     |
|                                                  |                             | `Not a valid Quickpick`                                            |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 2

```py
"""Validate a Lotto Quick pick."""

LOTTO_NUMBERS = 6
MIN_LOTTO = 1
MAX_LOTTO = 47


def main():
    """Main Method"""
    values_string = input("Enter the numbers separated by spaces: ")
    numbers = [int(value) for value in values_string.split()]

    if (len(numbers) == LOTTO_NUMBERS
            and min(numbers) >= MIN_LOTTO
            and max(numbers) <= MAX_LOTTO
            and len(set(numbers)) == LOTTO_NUMBERS
            and numbers == sorted(numbers)):
        print("Valid Quickpick")
    else:
        print("Not a valid Quickpick")


if __name__ == "__main__":
    main()
```

---

### Question 3

Write a program which checks how many of the 6 winning Lotto numbers a player has matched.

The program should:

- Input the winning numbers as a single string, separated by spaces
- Create a list containing the individual winning numbers, using `winning_list = winning_numbers.split()`
- Input the player's numbers as a single string, separated by spaces
- Create a list containing the player's numbers (in the same way as the second step, above)
- Initialise a variable `count` to zero; this will count how many numbers have been matched
- For each of the player's numbers
  - If the player's number is in the winning numbers list:
    - Increase `count` by 1
- Display how many numbers the player matched

For example:

| Test                               | Input              | Result                                              |
|------------------------------------|--------------------|-----------------------------------------------------|
| `# Jackpot winner - matched all 6` | `6 12 22 27 42 46` | `Enter the winning lotto numbers: 6 12 22 27 42 46` |
|                                    | `6 12 22 27 42 46` | `Enter your numbers: 6 12 22 27 42 46`              |
|                                    |                    | `You matched 6 numbers`                             |
| `# Matched none`                   | `6 12 22 27 42 46` | `Enter the winning lotto numbers: 6 12 22 27 42 46` |
|                                    | `1 4 17 8 9 23`    | `Enter your numbers: 1 4 17 8 9 23`                 |
|                                    |                    | `You matched 0 numbers`                             |
| `# Matched 2 numbers`              | `6 12 22 27 42 46` | `Enter the winning lotto numbers: 6 12 22 27 42 46` |
|                                    | `5 13 17 6 18 42`  | `Enter your numbers: 5 13 17 6 18 42`               |
|                                    |                    | `You matched 2 numbers`                             |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 3

```py
"""Count matching Lotto numbers."""


def main():
    """Main Method"""
    winning_numbers = input("Enter the winning lotto numbers: ")
    winning_list = winning_numbers.split()

    player_numbers = input("Enter your numbers: ")
    player_list = player_numbers.split()

    count = 0

    for number in player_list:
        if number in winning_list:
            count += 1

    print(f"You matched {count} numbers")


if __name__ == "__main__":
    main()
```

---

### Question 4

Write a program which inputs a text string and uses ***one*** of the following algorithms to calculate and display the frequencies of each letter, and the most frequent letter. You'll find it useful to import **ascii_lowercase** from the **string** module.

**Important**: You **must** use either a `list` or a `set` to implement the algorithm. You ***may not*** use a dictionary or any other data structure (apart from a list or set). If you use a dictionary or any other data structure (apart from a list or set) in your solution, your program will be ***manually awarded zero marks***.

**Version 1: Count each letter of the Alphabet**

```sudo
Input the text and convert to lowercase
Create an empty list for the frequencies
For each letter of the alphabet
    Count the frequency of the letter in the text and add it to the frequencies
Display the letters and their frequencies
Determine and display the most frequent letter
```

**Version 2: Process each letter of the text**

```sudo
Input the text and convert to lowercase
Create a list of the frequencies of the 26 letters, initialised to zero
For each character in the text
    If the character is a letter
        Find the index of the letter in the alphabet (use ascii_lowercase.index(character))
        Increase by 1 the value of the corresponding element in the frequencies list
Display the letters and their frequencies
Determine and display the most frequent letter
```

**Version 3: Process each unique letter of the text**

```sudo
Input the text and convert to lowercase
Create a list of the frequencies of the 26 letters
Use a set to get the unique characters in the text (use set(text))
For each character in the set
    If the character is a letter
        Find the index of the letter in the alphabet (use ascii_lowercase.index(character))
        Count the number of times this letter appears in the text (use text.count(character))
        Store the count in the corresponding element of the frequencies list
Display the letters and their frequencies
Determine and display the most frequent letter
```

Note: The following code was used to tabulate the results:

```python
print("\nLetter Frequency")
for letter,frequency in zip(ascii_lowercase,frequencies):
    print(f"{letter:^5}{frequency:^9}")
```

For example:

| Test                              | Input                                                       | Result                                                                      |
|-----------------------------------|-------------------------------------------------------------|-----------------------------------------------------------------------------|
| `# Groucho Marx`                  | `I refuse to join any club that would have me as a member.` | `Enter the text: I refuse to join any club that would have me as a member.` |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Letter Frequency`                                                          |
|                                   |                                                             | `   a       5`                                                              |
|                                   |                                                             | `   b       2`                                                              |
|                                   |                                                             | `   c       1`                                                              |
|                                   |                                                             | `   d       1`                                                              |
|                                   |                                                             | `   e       6`                                                              |
|                                   |                                                             | `   f       1`                                                              |
|                                   |                                                             | `   g       0`                                                              |
|                                   |                                                             | `   h       2`                                                              |
|                                   |                                                             | `   i       2`                                                              |
|                                   |                                                             | `   j       1`                                                              |
|                                   |                                                             | `   k       0`                                                              |
|                                   |                                                             | `   l       2`                                                              |
|                                   |                                                             | `   m       3`                                                              |
|                                   |                                                             | `   n       2`                                                              |
|                                   |                                                             | `   o       3`                                                              |
|                                   |                                                             | `   p       0`                                                              |
|                                   |                                                             | `   q       0`                                                              |
|                                   |                                                             | `   r       2`                                                              |
|                                   |                                                             | `   s       2`                                                              |
|                                   |                                                             | `   t       3`                                                              |
|                                   |                                                             | `   u       3`                                                              |
|                                   |                                                             | `   v       1`                                                              |
|                                   |                                                             | `   w       1`                                                              |
|                                   |                                                             | `   x       0`                                                              |
|                                   |                                                             | `   y       1`                                                              |
|                                   |                                                             | `   z       0`                                                              |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Most frequent letter: e`                                                   |
| `# Pangram 1: Quick brown fox`    | `The quick brown fox jumps over the lazy dog.`              | `Enter the text: The quick brown fox jumps over the lazy dog.`              |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Letter Frequency`                                                          |
|                                   |                                                             | `   a       1`                                                              |
|                                   |                                                             | `   b       1`                                                              |
|                                   |                                                             | `   c       1`                                                              |
|                                   |                                                             | `   d       1`                                                              |
|                                   |                                                             | `   e       3`                                                              |
|                                   |                                                             | `   f       1`                                                              |
|                                   |                                                             | `   g       1`                                                              |
|                                   |                                                             | `   h       2`                                                              |
|                                   |                                                             | `   i       1`                                                              |
|                                   |                                                             | `   j       1`                                                              |
|                                   |                                                             | `   k       1`                                                              |
|                                   |                                                             | `   l       1`                                                              |
|                                   |                                                             | `   m       1`                                                              |
|                                   |                                                             | `   n       1`                                                              |
|                                   |                                                             | `   o       4`                                                              |
|                                   |                                                             | `   p       1`                                                              |
|                                   |                                                             | `   q       1`                                                              |
|                                   |                                                             | `   r       2`                                                              |
|                                   |                                                             | `   s       1`                                                              |
|                                   |                                                             | `   t       2`                                                              |
|                                   |                                                             | `   u       2`                                                              |
|                                   |                                                             | `   v       1`                                                              |
|                                   |                                                             | `   w       1`                                                              |
|                                   |                                                             | `   x       1`                                                              |
|                                   |                                                             | `   y       1`                                                              |
|                                   |                                                             | `   z       1`                                                              |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Most frequent letter: o`                                                   |
| `# Pangram 2: Hexing wizard bots` | `Five hexing wizard bots jump quickly.`                     | `Enter the text: Five hexing wizard bots jump quickly.`                     |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Letter Frequency`                                                          |
|                                   |                                                             | `   a       1`                                                              |
|                                   |                                                             | `   b       1`                                                              |
|                                   |                                                             | `   c       1`                                                              |
|                                   |                                                             | `   d       1`                                                              |
|                                   |                                                             | `   e       2`                                                              |
|                                   |                                                             | `   f       1`                                                              |
|                                   |                                                             | `   g       1`                                                              |
|                                   |                                                             | `   h       1`                                                              |
|                                   |                                                             | `   i       4`                                                              |
|                                   |                                                             | `   j       1`                                                              |
|                                   |                                                             | `   k       1`                                                              |
|                                   |                                                             | `   l       1`                                                              |
|                                   |                                                             | `   m       1`                                                              |
|                                   |                                                             | `   n       1`                                                              |
|                                   |                                                             | `   o       1`                                                              |
|                                   |                                                             | `   p       1`                                                              |
|                                   |                                                             | `   q       1`                                                              |
|                                   |                                                             | `   r       1`                                                              |
|                                   |                                                             | `   s       1`                                                              |
|                                   |                                                             | `   t       1`                                                              |
|                                   |                                                             | `   u       2`                                                              |
|                                   |                                                             | `   v       1`                                                              |
|                                   |                                                             | `   w       1`                                                              |
|                                   |                                                             | `   x       1`                                                              |
|                                   |                                                             | `   y       1`                                                              |
|                                   |                                                             | `   z       1`                                                              |
|                                   |                                                             |                                                                             |
|                                   |                                                             | `Most frequent letter: i`                                                   |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 4

```py
"""Calculate letter frequencies using a list."""

from string import ascii_lowercase


def main():
    """Main Method"""
    text = input("Enter the text: ").lower()
    frequencies = []

    for letter in ascii_lowercase:
        frequencies.append(text.count(letter))

    output = "\nLetter Frequency\n"

    for letter, frequency in zip(ascii_lowercase, frequencies):
        output += f"{letter:^5}{frequency:^9}\n"

    most_frequent = ascii_lowercase[frequencies.index(max(frequencies))]
    output += f"\nMost frequent letter: {most_frequent}"

    print(output)


if __name__ == "__main__":
    main()
```

---

### Question 5

Write a Python program which repeatedly inputs a sequence of values separated by spaces and displays the list of values that appear in exactly one of the input series, sorted in order.

One approach is as follows:

```sudo
Create an empty list exactly_one for values that appear in exactly one series
Create an empty list for the duplicates (the values that appear in more that one input series)
Input a series of values (or qq to Finish)
While the series of values is not equal to 'qq'
    For each value in the series
        If the value is already in the exactly_one list
            then remove it from the exactly_one list (because its a duplicate)
            and add it to the duplicates list
    Otherwise if the value is not in the duplicates list
        Add it to the exactly_one list
    Input a series of values (or Enter to Finish)
Display the sorted exactly_one list
```

For example:

| Test                  | Input           | Result                                                             |
|-----------------------|-----------------|--------------------------------------------------------------------|
| `# Numbers 1`         | `5 3 9 6 7 0`   | `Enter values separated by spaces (qq to finish): 5 3 9 6 7 0`     |
|                       | `5 8 9 1`       | `Enter values separated by spaces (qq to finish): 5 8 9 1`         |
|                       | `4 6 7 8 2`     | `Enter values separated by spaces (qq to finish): 4 6 7 8 2`       |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`              |
|                       |                 | `Results: ['0', '1', '2', '3', '4']`                               |
| `# Numbers 2`         | `17 4 6 0 2 11` | `Enter values separated by spaces (qq to finish): 17 4 6 0 2 11`   |
|                       | `16 4 17 6 1`   | `Enter values separated by spaces (qq to finish): 16 4 17 6 1`     |
|                       | `9 4 8 17`      | `Enter values separated by spaces (qq to finish): 9 4 8 17`        |
|                       | `2 18 12 11`    | `Enter values separated by spaces (qq to finish): 2 18 12 11`      |
|                       | `1 6 4 17`      | `Enter values separated by spaces (qq to finish): 1 6 4 17`        |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`              |
|                       |                 | `Results: ['0', '12', '16', '18', '8', '9']`                       |
| `# Lowercase Letters` | `x d f s k`     | `Enter values separated by spaces (qq to finish): x d f s k`       |
|                       | `a u p n o g`   | `Enter values separated by spaces (qq to finish): a u p n o g`     |
|                       | `l i p g k`     | `Enter values separated by spaces (qq to finish): l i p g k`       |
|                       | `a i z p`       | `Enter values separated by spaces (qq to finish): a i z p`         |
|                       | `f o n e`       | `Enter values separated by spaces (qq to finish): f o n e`         |
|                       | `o a t g i k z` | `Enter values separated by spaces (qq to finish): o a t g i k z`   |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`              |
|                       |                 | `Results: ['d', 'e', 'l', 's', 't', 'u', 'x']`                     |
| `# Uppercase Letters` | `W L M`         | `Enter values separated by spaces (qq to finish): W L M`           |
|                       | `T M O`         | `Enter values separated by spaces (qq to finish): T M O`           |
|                       | `E P U V`       | `Enter values separated by spaces (qq to finish): E P U V`         |
|                       | `C R A T`       | `Enter values separated by spaces (qq to finish): C R A T`         |
|                       | `D G B A E`     | `Enter values separated by spaces (qq to finish): D G B A E`       |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`              |
|                       |                 | `Results: ['B', 'C', 'D', 'G', 'L', 'O', 'P', 'R', 'U', 'V', 'W']` |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 5

```py
"""Find values appearing in exactly one input series."""

EXIT_CODE = "qq"


def main():
    """Main Method"""
    exactly_one = []
    duplicates = []

    prompt = f"Enter values separated by spaces ({EXIT_CODE} to finish): "
    values_str = input(prompt)

    while values_str != EXIT_CODE:
        for value in set(values_str.split()):
            if value in exactly_one:
                exactly_one.remove(value)
                duplicates.append(value)
            elif value not in duplicates:
                exactly_one.append(value)

        values_str = input(prompt)

    output = f"Results: {sorted(exactly_one)}"
    print(output)


if __name__ == "__main__":
    main()
```

---

### Question 6

Write a Python program which repeatedly inputs a series of values separated by spaces and displays the list of duplicate values, that is, the values that appear in more than one input series, sorted in increasing order.

One approach is as follows:

```sudo
Create an empty set seen for values that have been seen already
Create an empty set for the results (the duplicate values)
Input a series of values (or qq to Finish)
While the series of values is not equal to 'qq'
    Convert the series of values to a set (this is the current set)
    Add the values that appear in both the current set and seen to the results set
    Add the values from the current set into seen
    Input a series of values (or Enter to Finish)
Display the results set as a sorted list
```

Hints:

1. To convert the series of values to a set: `set(values_str.split())`
2. Use set *intersection* to get the values in both **current** and **seen**
3. Use set *union* to add values from one set to another

For example:

| Test                  | Input           | Result                                                           |
|-----------------------|-----------------|------------------------------------------------------------------|
| `# Numbers 1`         | `5 3 9 6 7 0`   | `Enter values separated by spaces (qq to finish): 5 3 9 6 7 0`   |
|                       | `5 8 9 1`       | `Enter values separated by spaces (qq to finish): 5 8 9 1`       |
|                       | `4 6 7 8 2`     | `Enter values separated by spaces (qq to finish): 4 6 7 8 2`     |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`            |
|                       |                 | `Duplicates: ['5', '6', '7', '8', '9']`                          |
| `# Numbers 2`         | `17 4 6 0 2 11` | `Enter values separated by spaces (qq to finish): 17 4 6 0 2 11` |
|                       | `16 4 17 6 1`   | `Enter values separated by spaces (qq to finish): 16 4 17 6 1`   |
|                       | `9 4 8 17`      | `Enter values separated by spaces (qq to finish): 9 4 8 17`      |
|                       | `2 18 12 11`    | `Enter values separated by spaces (qq to finish): 2 18 12 11`    |
|                       | `1 6 4 17`      | `Enter values separated by spaces (qq to finish): 1 6 4 17`      |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`            |
|                       |                 | `Duplicates: ['1', '11', '17', '2', '4', '6']`                   |
| `# Lowercase Letters` | `x d f s k`     | `Enter values separated by spaces (qq to finish): x d f s k`     |
|                       | `a u p n o g`   | `Enter values separated by spaces (qq to finish): a u p n o g`   |
|                       | `l i p g k`     | `Enter values separated by spaces (qq to finish): l i p g k`     |
|                       | `a i z p`       | `Enter values separated by spaces (qq to finish): a i z p`       |
|                       | `f o n e`       | `Enter values separated by spaces (qq to finish): f o n e`       |
|                       | `o a t g i k z` | `Enter values separated by spaces (qq to finish): o a t g i k z` |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`            |
|                       |                 | `Duplicates: ['a', 'f', 'g', 'i', 'k', 'n', 'o', 'p', 'z']`      |
| `# Uppercase Letters` | `W L M`         | `Enter values separated by spaces (qq to finish): W L M`         |
|                       | `T M O`         | `Enter values separated by spaces (qq to finish): T M O`         |
|                       | `E P U V`       | `Enter values separated by spaces (qq to finish): E P U V`       |
|                       | `C R A T`       | `Enter values separated by spaces (qq to finish): C R A T`       |
|                       | `D G B A E`     | `Enter values separated by spaces (qq to finish): D G B A E`     |
|                       | `qq`            | `Enter values separated by spaces (qq to finish): qq`            |
|                       |                 | `Duplicates: ['A', 'E', 'M', 'T']`                               |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 6

```py
"""Find values appearing in more than one input series."""

EXIT_CODE = "qq"


def main():
    """Main Method"""
    seen = set()
    duplicates = set()

    prompt = f"Enter values separated by spaces ({EXIT_CODE} to finish): "
    values_str = input(prompt)

    while values_str != EXIT_CODE:
        current = set(values_str.split())
        duplicates = duplicates.union(current.intersection(seen))
        seen = seen.union(current)

        values_str = input(prompt)

    output = f"Duplicates: {sorted(duplicates)}"
    print(output)


if __name__ == "__main__":
    main()
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)

## Downloadable code

| Python file                                                                                                                            | Check     |
|----------------------------------------------------------------------------------------------------------------------------------------|-----------|
| [![py] week-05-data-structures-coderunner-solution-01.py](../python/answer-snippets/week-05-data-structures-coderunner-solution-01.py) | Syntax OK |

