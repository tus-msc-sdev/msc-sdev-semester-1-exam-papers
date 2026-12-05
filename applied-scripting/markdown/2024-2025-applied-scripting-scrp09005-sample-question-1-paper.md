# SCRP09005 Applied Scripting: Semester 2 Sample Question 1 2024/2025: Solution

[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)

| File        | [![pdf] AS_2024_25_S2_SampleQuestion1][o-link] | [![png]][png-link] | [![moodle]][m-link] |
|-------------|------------------------------------------------|--------------------|---------------------|
| **Created** | Mar 31, 2025 - 08:34:41                        |                    |                     |
|             |                                                |                    |                     |

<!-- Reusable icon and file link references -->

[moodle]: https://the-moodler.github.io/assets/v/latest/site-icons/moodle-16.png
[pdf]: https://the-moodler.github.io/assets/v/latest/file-icons/p/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/folder/view.php?id=928527>
[o-link]: <../pdf/2024-2025-applied-scripting-scrp09005-sample-question-1-paper.pdf>

[png]: https://the-moodler.github.io/assets/v/latest/file-icons/p/png-16.png

[png-link]: <../png/2024-2025-applied-scripting-scrp09005-sample-question-1-paper.md>

---

## Exam Paper Details

**Applied Scripting 2024/2025, Semester 2 - Sample Question 1**

There's no official solution for this sample question; a worked, tested answer follows the question, and is also in [../python/2024-2025-applied-scripting-scrp09005-sample-question-1-solution.py](../python/2024-2025-applied-scripting-scrp09005-sample-question-1-solution.py). The same IMO number question, with an official solution, is Question 1 of the [Winter 2024/2025 exam](2024-2025-applied-scripting-scrp09005-winter-paper.md).

---

## Question 1

**[Total Marks: 20]**

### Question 1.a

**[9 Marks]**

The IMO number of the International Maritime Organization consists of the three letters "IMO" followed by a seven-digit number, which itself consists of a six-digit unique identification number followed by a check digit.

The integrity of an IMO number can be verified using its check digit. This is done by multiplying each of the first six digits by a factor of 7 to 2 corresponding to their position from left to right. The rightmost digit of this sum is the check digit. For example, for IMO9074729:

```text
(9×7) + (0×6) + (7×5) + (4×4) + (7×3) + (2×2) = 139
```

The rightmost digit of the result, 139, is 9, which is equal to the check digit.

For part (a), you may not import any modules, functions or features.

**1.** Write a Python function which takes a single string parameter representing the seven digits of an IMO number and returns a boolean value indicating whether or not the check digit is correct. Include a suitable documentation string for this function.

**2.** Write a Python function which takes a single string parameter representing an IMO number and returns a boolean value indicating whether or not it is a valid IMO number, according to the above definition. Include a suitable documentation string for this function.

### Answer 1.a

```python
def is_correct_imo_check_digit(digits):
    """
    Check the check digit of the seven digits of an IMO number.

    Each of the first six digits is multiplied by 7, 6, 5, 4, 3 and 2 in turn,
    from left to right; the rightmost digit of the sum must equal the seventh digit.

    Parameters
    ----------
    digits : str
        The seven digits of an IMO number, e.g. "9074729".

    Returns
    -------
    bool
        True if the check digit is correct, False otherwise.
    """
    total = 0
    for position in range(6):
        total += int(digits[position]) * (7 - position)
    return total % 10 == int(digits[6])

def is_valid_imo_number(imo_number):
    """
    Check whether a string is a valid IMO number: the letters "IMO" followed by
    seven digits whose check digit is correct.

    Parameters
    ----------
    imo_number : str
        The IMO number to check, e.g. "IMO9074729".

    Returns
    -------
    bool
        True if the IMO number is valid, False otherwise.
    """
    digits = imo_number[3:]
    return (imo_number.startswith("IMO") and len(digits) == 7 and digits.isdigit()
            and is_correct_imo_check_digit(digits))
```

> [!TIP]
> Check the length and `isdigit()` *before* calling the check-digit function. `"IMO19074729"` has eight digits, and without the length check the first seven would be checked on their own.

### Question 1.b

**[8 Marks]**

For Part (b) you may only import pytest and the functions from Part (a), and nothing else.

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

**3.** Include code which runs the unit tests from parts (b)(i) and (b)(ii) with verbosity enabled. *(Printed as "(c)(i) and (c)(ii)".)*

### Answer 1.b

```python
import pytest
from imo import is_correct_imo_check_digit, is_valid_imo_number

def test_check_digit_correct():
    assert is_correct_imo_check_digit("9074729") is True

def test_check_digit_wrong():
    assert is_correct_imo_check_digit("9074728") is False

def test_valid_imo_number():
    assert is_valid_imo_number("IMO9074729") is True

def test_wrong_check_digit():
    assert is_valid_imo_number("IMO9074728") is False

def test_too_many_digits():
    assert is_valid_imo_number("IMO19074729") is False

def test_wrong_letters():
    assert is_valid_imo_number("INO9074729") is False

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

### Question 1.c

**[2 Marks]**

For Part (c) you may only import `perf_counter` from the `time` module, and nothing else.

Write a Python program which uses `perf_counter()` to measure and display the execution time of the function from part (a)(i).

> [!NOTE]
> The parts add up to 19 marks, not the 20 in the heading.

### Answer 1.c

```python
from time import perf_counter
from imo import is_correct_imo_check_digit

start = perf_counter()
is_correct_imo_check_digit("9074729")
end = perf_counter()
print(f"is_correct_imo_check_digit took {end - start:.8f} seconds")
```

> [!NOTE]
> The paper only allows `perf_counter` to be imported "and nothing else", but the program needs the function it's timing too: import it from your part (a) file, or put part (c) in that file.
