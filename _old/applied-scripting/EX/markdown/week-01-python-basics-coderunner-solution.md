# Python basics · CodeRunner: Solution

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

[q-link]: <week-01-python-basics-coderunner-paper.md>
[s-link]: <week-01-python-basics-coderunner-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928403>

---

> [!NOTE]
> Existing submitted code recovered from the saved private quiz review; it is not an examiner marking scheme.

## Answer 1

```python
# Student ID: A00349034

snake_input = input("Enter the variable name in snake_case: ")

words = snake_input.replace("_", " ")
words = words.title()
camel_case = words.replace(" ", "")
camel_case = camel_case[:1].lower() + camel_case[1:]

print(f"The equivalent variable name in camelCase is: {camel_case}")
```

## Answer 2

```python
# Question 2 - Superhero name
# Student ID: A00349034

colour = input("Enter the name of your favourite colour: ")
animal_name = input("Enter the name of your favourite animal: ")

superhero_name = f"{colour.capitalize()} {animal_name.capitalize()}"

print(f"Your Superhero Name is: {superhero_name}")
```

## Answer 3

```python
# Question 3 - Username from full name
# Student ID: A00349034

fullname = input("Enter your first and last names, separated by a space: ")
firstname, lastname = fullname.split()

username = (firstname + lastname[0]).lower()

print(f"Your username is: {username}")
```

## Answer 4

```python
# Question 4 - Convert Feet and inches to metres
# Student ID: A00349034

INCHES_PER_FOOT = 12
CM_PER_INCH = 2.54
CM_PER_METRE = 100

feet = float(input("Enter the number of feet: "))
inches = float(input("Enter the number of inches: "))

total_inches = feet * INCHES_PER_FOOT + inches
centimetres = total_inches * CM_PER_INCH
metres = centimetres / CM_PER_METRE

print(f"The distance in metres is {metres:.4f} metres")
```

## Answer 5

```python
# Question 5 - TCP throughput limit
# Student ID: A00349034

from math import sqrt

max_segment_size = int(input("Enter the maximum segment size: "))
round_trip_time = float(input("Enter the round-trip time: "))
probability_loss = float(input("Enter the probability of packet loss: "))

throughput_limit = max_segment_size / (round_trip_time * sqrt(probability_loss))

print(f"Limit is {throughput_limit:.2f}")
```

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)

## Downloadable code

| Python file                                                                                                                        | Check     |
|------------------------------------------------------------------------------------------------------------------------------------|-----------|
| [![py] week-01-python-basics-coderunner-solution-01.py](../python/answer-snippets/week-01-python-basics-coderunner-solution-01.py) | Syntax OK |
| [![py] week-01-python-basics-coderunner-solution-02.py](../python/answer-snippets/week-01-python-basics-coderunner-solution-02.py) | Syntax OK |
| [![py] week-01-python-basics-coderunner-solution-03.py](../python/answer-snippets/week-01-python-basics-coderunner-solution-03.py) | Syntax OK |
| [![py] week-01-python-basics-coderunner-solution-04.py](../python/answer-snippets/week-01-python-basics-coderunner-solution-04.py) | Syntax OK |
| [![py] week-01-python-basics-coderunner-solution-05.py](../python/answer-snippets/week-01-python-basics-coderunner-solution-05.py) | Syntax OK |

