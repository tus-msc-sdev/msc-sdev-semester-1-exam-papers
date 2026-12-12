# Decision making · CodeRunner: Solution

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

[q-link]: <week-02-decisions-coderunner-paper.md>
[s-link]: <week-02-decisions-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928416>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

### Question 1

The format of a Personal Public Services Number (simplified version) is 8765432A where A represents any single letter.

Using only string processing features (no loops/lists/regular expressions) design, write and test a Python program which will determine whether or not an input PPSN is valid.  

For example:

| Test                                      | Input     | Result                    |
|-------------------------------------------|-----------|---------------------------|
| \# Valid PPSN 1                           | 8765432A  | Enter the PPSN: 8765432A  |
|                                           |           | PPSN is Valid             |
| \# Valid PPSN 2                           | 1234567B  | Enter the PPSN: 1234567B  |
|                                           |           | PPSN is Valid             |
| \# Invalid - no letter                    | 1234567   | Enter the PPSN: 1234567   |
|                                           |           | PPSN is not valid         |
| \# Invalid - extra digit, no letter       | 12345678  | Enter the PPSN: 12345678  |
|                                           |           | PPSN is not valid         |
| \# Invalid - extra digit                  | 12345678C | Enter the PPSN: 12345678C |
|                                           |           | PPSN is not valid         |
| \# Invalid - extra letter                 | 1234567DE | Enter the PPSN: 1234567DE |
|                                           |           | PPSN is not valid         |
| \# Invalid - too few digits               | 123456F   | Enter the PPSN: 123456F   |
|                                           |           | PPSN is not valid         |
| \# Invalid - too few digits, extra letter | 123456GH  | Enter the PPSN: 123456GH  |
|                                           |           | PPSN is not valid         |
| \# Invalid - all digits                   | 12345678  | Enter the PPSN: 12345678  |
|                                           |           | PPSN is not valid         |
| \# Invalid - all letters                  | ABCDEFGH  | Enter the PPSN: ABCDEFGH  |
|                                           |           | PPSN is not valid         |
| \# Invalid - non-alphanumeric character   | 1234?67B  | Enter the PPSN: 1234?67B  |
|                                           |           | PPSN is not valid         |
| \# Invalid - letter in incorrect position | A1234567  | Enter the PPSN: A1234567  |
|                                           |           | PPSN is not valid         |

Answer:(penalty regime: 10, 20, ... %)

### Answer 1

```python
ppsn = input("Enter the PPSN: ")

digits = ppsn[:7]
letter = ppsn[7:]

if len(ppsn) == 8 and digits.isdigit() and letter.isalpha():
    print("PPSN is Valid")
else:
    print("PPSN is not valid")
```

---

### Question 2

The VAT (Value Added Tax) Rates for Ireland are:

| Category  |  Rate |
|-----------|------:|
| Standard  |   23% |
| Reduced   | 13.5% |
| Lower     |    9% |
| Livestock |  4.8% |
| Exempt    |    0% |

Write a program which inputs the price of an item and the VAT category, and then calculates and displays the VAT due and the total price, both to 2 decimal places.

For example:

| Input     | Result                               |
|-----------|--------------------------------------|
| 1200      | Enter price of the item: 1200        |
| Standard  | Enter VAT category: Standard         |
|           | VAT due is 276.00                    |
|           | Total price including VAT is 1476.00 |
| 9.99      | Enter price of the item: 9.99        |
| reduced   | Enter VAT category: reduced          |
|           | VAT due is 1.35                      |
|           | Total price including VAT is 11.34   |
| 55        | Enter price of the item: 55          |
| Lower     | Enter VAT category: Lower            |
|           | VAT due is 4.95                      |
|           | Total price including VAT is 59.95   |
| 1300      | Enter price of the item: 1300        |
| Livestock | Enter VAT category: Livestock        |
|           | VAT due is 62.40                     |
|           | Total price including VAT is 1362.40 |
| 49.99     | Enter price of the item: 49.99       |
| exempt    | Enter VAT category: exempt           |
|           | VAT due is 0.00                      |
|           | Total price including VAT is 49.99   |

Answer:(penalty regime: 10, 20, ... %)

### Answer 2

```python
price = float(input("Enter price of the item: "))
category = input("Enter VAT category: ")

name = category.lower()
if name == "standard":
    rate = 0.23
elif name == "reduced":
    rate = 0.135
elif name == "lower":
    rate = 0.09
elif name == "livestock":
    rate = 0.048
elif name == "exempt":
    rate = 0.0
else:
    rate = None

if rate is None:
    print("Invalid VAT category")
else:
    vat = price * rate
    total = price + vat
    print(f"VAT due is {vat:.2f}")
    print(f"Total price including VAT is {total:.2f}")
```

---

### Question 3

In many companies, employees are paid a basic hourly rate for all hours worked up to 35; if more than 35 hours are worked, then the additional overtime hours are paid at time-and-a-half.  

Write a program to input an employee's hourly rate of pay, and the number of hours s/he worked this week, and then calculate and display the employee's weekly pay using the formulas:  

35 hours or less: weekly pay = hours worked x hourly pay

more than 35 hours: weekly pay = 35 x hourly pay + (hours worked - 35) x hourly pay x 1.5

The weekly pay should be displayed to 2 decimal places.

For example:

| Input | Result                           |
|-------|----------------------------------|
| 20    | Enter hours worked this week: 20 |
| 7.50  | Enter hourly rate of pay: 7.50   |
|       | Weekly pay is 150.00             |
| 35    | Enter hours worked this week: 35 |
| 10    | Enter hourly rate of pay: 10     |
|       | Weekly pay is 350.00             |
| 40    | Enter hours worked this week: 40 |
| 10    | Enter hourly rate of pay: 10     |
|       | Weekly pay is 425.00             |

Answer:(penalty regime: 10, 20, ... %)

### Answer 3

```python
hours = float(input("Enter hours worked this week: "))
rate = float(input("Enter hourly rate of pay: "))

if hours <= 35:
    pay = hours * rate
else:
    pay = 35 * rate + (hours - 35) * rate * 1.5

print(f"Weekly pay is {pay:.2f}")
```

---

### Question 4

An important System Administration task is to monitor the availability of disk space on a computer system:

- If there is no free space, the system might crash;
- If the percentage of free disk space is less than 5% then system performance degrades.
- If at least 5% disk space is available, then system performance is unaffected.

The formula to calculate the percentage free space is:  

$$
\textit{percent free} = 100 \ast \frac{\textit{total disk space} - \textit{amount used}}{\textit{total disk space}}
$$

Write and test a Python program which will input the total disk space and the amount used. The program should then  

- check if the amount used exceeds the total disk space; if it does, then a message should be displayed indicating that the input data is invalid;
- otherwise calculate and display the percentage of free space to 1 decimal place. It should then determine and display a message based on the amount of free space.

For example:

| Input | Result                             |
|-------|------------------------------------|
| 500   | Enter total space: 500             |
| 4500  | Enter amount used: 4500            |
|       | Invalid input                      |
| 500   | Enter total space: 500             |
| 500   | Enter amount used: 500             |
|       | The percentage free space is 0.0%  |
|       | Warning: system full               |
| 500   | Enter total space: 500             |
| 489   | Enter amount used: 489             |
|       | The percentage free space is 2.2%  |
|       | Warning, low disk space            |
| 500   | Enter total space: 500             |
| 350   | Enter amount used: 350             |
|       | The percentage free space is 30.0% |
|       | System has sufficient disk space   |

Answer:(penalty regime: 10, 20, ... %)

### Answer 4

```python
total = float(input("Enter total space: "))
used = float(input("Enter amount used: "))

if used > total:
    print("Invalid input")
else:
    percent_free = 100 * (total - used) / total
    print(f"The percentage free space is {percent_free:.1f}%")
    if used == total:
        print("Warning: system full")
    elif percent_free < 5:
        print("Warning, low disk space")
    else:
        print("System has sufficient disk space")
```

---

### Question 5

A new reality TV show is looking for single people aged between 18 and 35 to take part.

Write a program which inputs a person's age and marital status and displays a message indicating whether or not the person is suitable for the TV show.

For example:

| Input   | Result                               |
|---------|--------------------------------------|
| 17      | Enter your age: 17                   |
| single  | Enter your marital status: single    |
|         | You are not suitable for the TV show |
| 17      | Enter your age: 17                   |
| Single  | Enter your marital status: Single    |
|         | You are not suitable for the TV show |
| 18      | Enter your age: 18                   |
| single  | Enter your marital status: single    |
|         | You are suitable for the TV show     |
| 18      | Enter your age: 18                   |
| Single  | Enter your marital status: Single    |
|         | You are suitable for the TV show     |
| 18      | Enter your age: 18                   |
| married | Enter your marital status: married   |
|         | You are not suitable for the TV show |
| 18      | Enter your age: 18                   |
| Married | Enter your marital status: Married   |
|         | You are not suitable for the TV show |
| 26      | Enter your age: 26                   |
| single  | Enter your marital status: single    |
|         | You are suitable for the TV show     |
| 26      | Enter your age: 26                   |
| Single  | Enter your marital status: Single    |
|         | You are suitable for the TV show     |
| 31      | Enter your age: 31                   |
| married | Enter your marital status: married   |
|         | You are not suitable for the TV show |
| 31      | Enter your age: 31                   |
| Married | Enter your marital status: Married   |
|         | You are not suitable for the TV show |
| 35      | Enter your age: 35                   |
| single  | Enter your marital status: single    |
|         | You are suitable for the TV show     |
| 35      | Enter your age: 35                   |
| Single  | Enter your marital status: Single    |
|         | You are suitable for the TV show     |
| 35      | Enter your age: 35                   |
| married | Enter your marital status: married   |
|         | You are not suitable for the TV show |
| 35      | Enter your age: 35                   |
| Married | Enter your marital status: Married   |
|         | You are not suitable for the TV show |
| 36      | Enter your age: 36                   |
| single  | Enter your marital status: single    |
|         | You are not suitable for the TV show |
| 36      | Enter your age: 36                   |
| Single  | Enter your marital status: Single    |
|         | You are not suitable for the TV show |
| 36      | Enter your age: 36                   |
| married | Enter your marital status: married   |
|         | You are not suitable for the TV show |
| 36      | Enter your age: 36                   |
| Married | Enter your marital status: Married   |
|         | You are not suitable for the TV show |

Answer:(penalty regime: 10, 20, ... %)

### Answer 5

```python
age = int(input("Enter your age: "))
status = input("Enter your marital status: ")

if 18 <= age <= 35 and status.lower() == "single":
    print("You are suitable for the TV show")
else:
    print("You are not suitable for the TV show")
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)

## Downloadable code

| Python file                                                                                                                | Check     |
|----------------------------------------------------------------------------------------------------------------------------|-----------|
| [![py] week-02-decisions-coderunner-solution-01.py](../python/answer-snippets/week-02-decisions-coderunner-solution-01.py) | Syntax OK |
| [![py] week-02-decisions-coderunner-solution-02.py](../python/answer-snippets/week-02-decisions-coderunner-solution-02.py) | Syntax OK |
| [![py] week-02-decisions-coderunner-solution-03.py](../python/answer-snippets/week-02-decisions-coderunner-solution-03.py) | Syntax OK |
| [![py] week-02-decisions-coderunner-solution-04.py](../python/answer-snippets/week-02-decisions-coderunner-solution-04.py) | Syntax OK |
| [![py] week-02-decisions-coderunner-solution-05.py](../python/answer-snippets/week-02-decisions-coderunner-solution-05.py) | Syntax OK |

