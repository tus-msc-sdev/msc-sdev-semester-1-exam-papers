# User-defined functions · CodeRunner: Solution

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

[q-link]: <week-04-functions-coderunner-paper.md>
[s-link]: <week-04-functions-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928437>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

Using Simple Interest, the final amount of money *A* is  

$$
A = P\left(1 + \frac{rt}{100}\right)
$$

where  

- P is the initial amount (the Principal)  
- r is the interest rate  
- t is the time in years

For example, \$10,000 invested at 3.875% for 5 years results in a final Amount of \$11,937.50  

(<https://www.calculatorsoup.com/calculators/financial/simple-interest-plus-principal-calculator.php>).

**Simple Interest Calculator**  

**Solve for:** Total P + I (A)  
**Where:** A = P(1 + rt)  
**Principal (P):**`$10,000.00`  
**Rate (r):**`3.875%` *per year*  
**Time (t):**`5` *years*  

**Answer:** A =`$11,937.50`

Write and document a function`calc_final_amount()` which takes parameters representing the interest rate, time in years and principal (with a default value of 100), and then calculates and returns the final amount.

**Important**: CodeRunner will test your function by running it using the test cases below. Just include your function definition, don't include any program code.

For example:

| Test                                                                                                                  | Result                     |
|-----------------------------------------------------------------------------------------------------------------------|----------------------------|
| `# Example from (https://www.calculatorsoup.com/calculators/financial/simple-interest-plus-principal-calculator.php)` | `Final Amount is 11937.50` |
| `print(f"Final Amount is {calc_final_amount(3.875, 5, 10000):.2f}")`                                                  |                            |
| `# 50000 at 0.01% for 1 year (https://www.moneyguideireland.com/best-savings-rates)`                                  | `Final Amount is 50005`    |
| `print(f"Final Amount is {calc_final_amount(0.01, 1, 50000):.0f}")`                                                   |                            |
| `# Default principal, 16.25%, 10 years`                                                                               | `Final Amount is 152.8`    |
| `print(f"Final Amount is {calc_final_amount(5.275, 10):.1f}")`                                                        |                            |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 1

```python
def calc_final_amount(rate, time, principal=100):
    """Return the final amount using Simple Interest: A = P(1 + rt/100).

    Args:
        rate (float): The interest rate as a percentage per year.
        time (int): The time in years.
        principal (int, optional): The initial amount. Defaults to 100.

    Returns:
        float: The final amount.
    """
    return principal * (1 + rate * time / 100)
```

---

### Question 2

The *Luhn Algorithm* is a check digit formula to validate ID numbers, such as the Canadian Social Insurance Number (SIN).

1. Write a function **calc_luhn_sum()** which take a single string parameter representing a series of digits and then calculates and returns the Luhn sum (the result of the Luhn Algorithm, as explained [here, page 16](https://moodle.midlands.tus.ie/mod/resource/view.php?id=928433 "Applications of User-Defined Functions"))
2. The Canadian Social Insurance Number (SIN) is a 9-digit number for which the Luhn sum is evenly divisible by 10. Write a function **is_valid_sin()** which takes a single string parameter representing a Canadian Social Insurance Number and returns a boolean value indicating whether or not it is a valid SIN.

**Important**: CodeRunner will test your functions by running them using the test cases below. Just include your function definitions, don't include any program code.

For example:

| Test                                          | Result                             |
|-----------------------------------------------|------------------------------------|
| `# Example from Wikipedia, Valid SIN`         | `calc_luhn_sum('046454286')=50`    |
| `print(f"{calc_luhn_sum('046454286')=}")`     | `is_valid_sin('046454286')=True`   |
| `print(f"{is_valid_sin('046454286')=}")`      |                                    |
| `# Another Valid SIN`                         | `calc_luhn_sum('502347735')=40`    |
| `print(f"{calc_luhn_sum('502347735')=}")`     | `is_valid_sin('502347735')=True`   |
| `print(f"{is_valid_sin('502347735')=}")`      |                                    |
| `# Invalid SIN (wrong Luhn Sum)`              | `calc_luhn_sum('046454287')=51`    |
| `print(f"{calc_luhn_sum('046454287')=}")`     | `is_valid_sin('046454287')=False`  |
| `print(f"{is_valid_sin('046454287')=}")`      |                                    |
| `# Invalid SIN (too many digits)`             | `calc_luhn_sum('8464542861')=39`   |
| `print(f"{calc_luhn_sum('8464542861')=}")`    | `is_valid_sin('8464542861')=False` |
| `print(f"{is_valid_sin('8464542861')=}")`     |                                    |
| `# Invalid SIN (too few digits)`              | `calc_luhn_sum('996454286')=60`    |
| `print(f"{calc_luhn_sum('996454286')=}")`     | `is_valid_sin('996454286')=True`   |
| `print(f"{is_valid_sin('996454286')=}")`      |                                    |
| `# Invalid SIN, contains a letter`            | `is_valid_sin('X46454286')=False`  |
| `print(f"{is_valid_sin('X46454286')=}")`      |                                    |
| `# Invalid SIN, contains a special character` | `is_valid_sin('5%2347735')=False`  |
| `print(f"{is_valid_sin('5%2347735')=}")`      |                                    |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 2

```python
def calc_luhn_sum(digits):
    """Return the Luhn sum of a string of digits.

    Working from the right, every second digit (starting with the second
    from the right) is doubled. A doubled value over 9 has 9 subtracted,
    which is the same as adding its two digits. All the values are added up.
    """
    total = 0
    position = 0
    for character in digits[::-1]:
        value = int(character)
        if position % 2 == 1:
            value = value * 2
            if value > 9:
                value = value - 9
        total = total + value
        position = position + 1
    return total


def is_valid_sin(sin):
    """Return True if sin is a valid Canadian SIN: 9 digits with a Luhn sum divisible by 10."""
    if len(sin) != 9 or not sin.isdigit():
        return False
    return calc_luhn_sum(sin) % 10 == 0
```

---

### Question 3

Write a Python function`camel_to_snake(identifier)` that converts a string from **camelCase** to **snake_case**.

You may only use string methods and control structures: no lists, lambdas, or other features not yet covered in the Applied Scripting module. You may assume there are no consecutive uppercase characters, e.g. HTTPRequest.

One approach is as follows:  

```sudo
   Set snake_name to an empty string
   For each character in the identifier
       If character is uppercase
           If snake_name is not empty
               Add an underscore to snake_name
           Add lowercase version of character to snake_name
       Otherwise
           Add character to snake_name
   Return snake_name
```

**Important**: CodeRunner will test your function by running it using the test cases below. Just include your function definition, don't include any program code.

For example:

| Test                                                  | Input                  | Result                                                              |
|-------------------------------------------------------|------------------------|---------------------------------------------------------------------|
| `# Typical camelCase example`                         | `camelCaseIdentifier`  | `camel_to_snake('camelCaseIdentifier')='camel_case_identifier'`     |
| `print(f"{camel_to_snake('camelCaseIdentifier')=}")`  |                        |                                                                     |
| `# Single internal capital`                           | `anotherExample`       | `camel_to_snake('anotherExample')='another_example'`                |
| `print(f"{camel_to_snake('anotherExample')=}")`       |                        |                                                                     |
| `# Already lowercase (no change)`                     | `simple`               | `camel_to_snake('simple')='simple'`                                 |
| `print(f"{camel_to_snake('simple')=}"`                |                        |                                                                     |
| `# Ends with a capital letter`                        | `testCaseX`            | `camel_to_snake('testCaseX')='test_case_x'`                         |
| `print(f"{camel_to_snake('testCaseX')=}")`            |                        |                                                                     |
| `# Long variable name`                                | `myVariableNameIsLong` | `camel_to_snake('myVariableNameIsLong')='my_variable_name_is_long'` |
| `print(f"{camel_to_snake('myVariableNameIsLong')=}")` |                        |                                                                     |
| `# Single lowercase character`                        | `x`                    | `camel_to_snake('x')='x'`                                           |
| `print(f"{camel_to_snake('x')=}")`                    |                        |                                                                     |
| `# Single uppercase character`                        | `X`                    | `camel_to_snake('X')='x'`                                           |
| `print(f"{camel_to_snake('X')=}")`                    |                        |                                                                     |
| `# Already in snake_case`                             | `already_snake_case`   | `camel_to_snake('already_snake_case')='already_snake_case'`         |
| `print(f"{camel_to_snake('already_snake_case')=}")`   |                        |                                                                     |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 3

```python
def camel_to_snake(identifier):
    """Convert a camelCase identifier to snake_case."""
    snake_name = ""
    for character in identifier:
        if character.isupper():
            if snake_name != "":
                snake_name = snake_name + "_"
            snake_name = snake_name + character.lower()
        else:
            snake_name = snake_name + character
    return snake_name
```

---

### Question 4

Define a function **is_valid_username(name)** that returns **True** only if all these are true:

- It is at least 5 characters long
- It contains only letters and digits (no spaces or punctuation)
- It does **not** start with a digit

Then write a program which uses a **while** loop to repeatedly prompt the user for a username until they provide a valid one.

**Important**: For this question you need to include your function definition **and** your program code.

For example:

| Test                                                    | Input        | Result                                  |
|---------------------------------------------------------|--------------|-----------------------------------------|
| `# Test function: valid, all lowercase, exactly length` | `aoife`      | `Enter a username: aoife`               |
| `print(f"{is_valid_username('aoife')=}")`               |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('aoife')=True`       |
| `# Test function: valid, mixed case`                    | `FearghaL`   | `Enter a username: FearghaL`            |
| `print(f"{is_valid_username('FearghaL')=}")`            |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('FearghaL')=True`    |
| `# Test function: valid, mixed case, and digits`        | `LAo1se`     | `Enter a username: LAo1se`              |
| `print(f"{is_valid_username('LAo1se')=}")`              |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('LAo1se')=True`      |
| `# Test function: invalid, too short`                   | `conn`       | `Enter a username: conn`                |
| `print(f"{is_valid_username('conn')=}")`                | `root1`      | `Invalid username, try again`           |
|                                                         |              | `Enter a username: root1`               |
|                                                         |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('conn')=False`       |
| `# Test function: invalid, starts with digit`           | `8conn`      | `Enter a username: 8conn`               |
| `print(f"{is_valid_username('8conn')=}")`               | `root1`      | `Invalid username, try again`           |
|                                                         |              | `Enter a username: root1`               |
|                                                         |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('8conn')=False`      |
| `# Right first time, mix of letters and digits`         | `deepak123`  | `Enter a username: deepak123`           |
|                                                         |              | `Username accepted`                     |
| `# Test function: invalid, contains non-alphanumeric`   | `jo_bloggs`  | `Enter a username: jo_bloggs`           |
| `print(f"{is_valid_username('jo_bloggs')=}")`           | `root1`      | `Invalid username, try again`           |
|                                                         |              | `Enter a username: root1`               |
|                                                         |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('jo_bloggs')=False`  |
| `# Test function: invalid, contains non-alphanumeric`   | `jo.bloggs`  | `Enter a username: jo.bloggs`           |
| `print(f"{is_valid_username('jo.bloggs')=}")`           | `root1`      | `Invalid username, try again`           |
|                                                         |              | `Enter a username: root1`               |
|                                                         |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('jo.bloggs')=False`  |
| `# Right first time, exact min length, all lowercase`   | `aoife`      | `Enter a username: aoife`               |
|                                                         |              | `Username accepted`                     |
| `# Test function: invalid, contains non-alphanumeric`   | `$jo_bloggs` | `Enter a username: $jo_bloggs`          |
| `print(f"{is_valid_username('$jo_bloggs')=}")`          | `root1`      | `Invalid username, try again`           |
|                                                         |              | `Enter a username: root1`               |
|                                                         |              | `Username accepted`                     |
|                                                         |              | `is_valid_username('$jo_bloggs')=False` |
| `# Repeatedly incorrect, then correct`                  | `12bob`      | `Enter a username: 12bob`               |
|                                                         | `b@b!`       | `Invalid username, try again`           |
|                                                         | `bob`        | `Enter a username: b@b!`                |
|                                                         | `bobby2`     | `Invalid username, try again`           |
|                                                         |              | `Enter a username: bob`                 |
|                                                         |              | `Invalid username, try again`           |
|                                                         |              | `Enter a username: bobby2`              |
|                                                         |              | `Username accepted`                     |

Answer:(penalty regime: 10, 20, ... %)

---

### Answer 4

```python
def is_valid_username(name):
    """Return True if name has at least 5 characters, only letters and digits, and does not start with a digit."""
    return len(name) >= 5 and name.isalnum() and not name[0].isdigit()

def main():
    """main method"""
    username = input("Enter a username: ")
        while not is_valid_username(username):
        print("Invalid username, try again")
        username = input("Enter a username: ")
    print("Username accepted")
```

---

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)

## Downloadable code

| Python file                                                                                                                | Check                                                   |
|----------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| [![py] week-04-functions-coderunner-solution-01.py](../python/answer-snippets/week-04-functions-coderunner-solution-01.py) | Syntax OK                                               |
| [![py] week-04-functions-coderunner-solution-02.py](../python/answer-snippets/week-04-functions-coderunner-solution-02.py) | Syntax OK                                               |
| [![py] week-04-functions-coderunner-solution-03.py](../python/answer-snippets/week-04-functions-coderunner-solution-03.py) | Syntax OK                                               |
| [![py] week-04-functions-coderunner-solution-04.py](../python/answer-snippets/week-04-functions-coderunner-solution-04.py) | Existing source syntax error: line 9, unexpected indent |

