# Dictionaries and datetime: Solution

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

[q-link]: <week-07-dictionaries-datetime-quiz-paper.md>
[s-link]: <week-07-dictionaries-datetime-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928464>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. There are a number of ways to create an empty dictionary. Which of the following is **_not_** the correct code to create an empty dictionary?
   - [ ] (a) `data_dict = dict()`
   - [ ] (b) `data_dict = {}`
   - [x] (c) `data_dict = new dict()`

   The correct answer is: `data_dict = new dict()`

2. There are a number of ways to initialise a dictionary. Which of the following is **_not_** the correct code to initialise a dictionary?
   - [ ] (a) `irish_dict = {1:"A haon", 2:"A dó", 3:"A trí"}`
   - [ ] (b) `irish_dict = dict([(1,"A haon"), (2,"A dó"), (3,"A trí")])`
   - [x] (c) `irish_dict = dict(1:"A haon", 2:"A dó", 3:"A trí")`

   The correct answer is: `irish_dict = dict(1:"A haon", 2:"A dó", 3:"A trí")`

3. For the `**irish_dict**` above, what does `len(irish_dict)` return?
   - [ ] (a) 0
   - [x] (b) 3
   - [ ] (c) 6
   - [ ] (d) 12

   The correct answer is: 3

4. For the `**irish_dict**` above, what's the result of `irish_dict[4]`?
   - [ ] (a) `None`
   - [x] (b) `KeyError`
   - [ ] (c) `IndexError`
   - [ ] (d) `ValueError`

   The correct answer is: `KeyError`

5. For the `**irish_dict**` above, what's the result of `irish_dict.get(4)`?
   - [ ] (a) `IndexError`
   - [x] (b) `None`
   - [ ] (c) `ValueError`
   - [ ] (d) `KeyError`

   The correct answer is: `None`

6. For the `**irish_dict**` above, what's the result of `irish_dict.get(4, "Unknown")`?
   - [ ] (a) `ValueError`
   - [x] (b) `'Unknown'`
   - [ ] (c) `None`
   - [ ] (d) `KeyError`

   The correct answer is: `'Unknown'`

7. For the `**irish_dict**` above, what's the result of `irish_dict.keys()`?
   - [x] (a) `dict_keys([1, 2, 3])`
   - [ ] (b) The tuple `(1,2,3)`
   - [ ] (c) The list `[1,2,3]`

   The correct answer is: `dict_keys([1, 2, 3])`

8. For the `**irish_dict**` above, what's the result of `irish_dict.values()`?
   - [ ] (a) The tuple `('A haon', 'A dó', 'A trí')`
   - [ ] (b) The list `['A haon', 'A dó', 'A trí']`
   - [x] (c) `dict_values(['A haon', 'A dó', 'A trí'])`

   The correct answer is: `dict_values(['A haon', 'A dó', 'A trí'])`

9. For the `**irish_dict**` above, what's the result of `irish_dict.items()`?
   - [ ] (a) A list of tuples `[(1, 'A haon'), (2, 'A dó'), (3, 'A trí')]`
   - [ ] (b) A tuple of lists `([1,2,3], ['A haon', 'A dó', 'A trí'])`
   - [x] (c) `dict_items([(1, 'A haon'), (2, 'A dó'), (3, 'A trí')])`

   The correct answer is: `dict_items([(1, 'A haon'), (2, 'A dó'), (3, 'A trí')])`

10. Which of the following dictionary comprehensions will create a dictionary containing {1:10, 2:20, ... 10:100}?
    - [ ] (a) `{ i:i*i for i in range(1,11) }`
    - [x] (b) `{ i:i*10 for i in range(1,11) }`
    - [ ] (c) `{ i:i*10 for i in range(1,10) }`
    - [ ] (d) `{ i:i*i for i in range(1,11) }`

    The correct answer is: `{ i:i*10 for i in range(1,11) }`

11. A string variable **`text`** contains a section of text (sentence or paragraph). Assuming the string variable **`ascii_lowercase`** has been imported from the `**string**` module, which of the following dictionary comprehensions will create a dictionary containing the frequencies of each letter in the text (ignoring case, e.g. 'T' and 't' should be treated as the same letter)? (The dictionary keys are the lowercase letters, the values are the frequencies of the letters). Hint: Try it in the interactive Python interpreter: `from string import ascii_lowercase` `text = "The quick brown fox jumps over a lazy dog"`
    - [ ] (a) `letter_frequencies = { character : text.count(character) for character in ascii_lowercase }`
    - [x] (b) `letter_frequencies = { character : text.lower().count(character) for character in ascii_lowercase }`
    - [ ] (c) `letter_frequencies = { character : ascii_lowercase.count(character) for character in text.lower() if character.isalpha() }`
    - [ ] (d) `letter_frequencies = { character : ascii_lowercase.count(character) for character in text }`

    The correct answer is: `letter_frequencies = { character : text.lower().count(character) for character in ascii_lowercase }`

12. For the `**letter_frequencies**` dictionary, which of the following correctly provides the highest frequency (the highest vaue)?
    - [x] (a) `max(letter_frequencies.values())`
    - [ ] (b) `max(letter_frequencies.keys())`
    - [ ] (c) `max(letter_frequencies)`
    - [ ] (d) `max(letter_frequencies,key=letter_frequencies.get)`

    The correct answer is: `max(letter_frequencies.values())`

13. For the `**letter_frequencies**` dictionary, which of the following correctly provides the most frequent letter (the letter with highest frequency)?
    - [x] (a) `max(letter_frequencies,key=letter_frequencies.get)`
    - [ ] (b) `max(letter_frequencies.keys())`
    - [ ] (c) `max(letter_frequencies.values())`
    - [ ] (d) `max(letter_frequencies)`

    The correct answer is: `max(letter_frequencies,key=letter_frequencies.get)`

14. A variable `**numbers**` contains a list of integers. The following code uses a `set` to generate a list of the distinct numbers in the **`numbers`** list: `distinct_numbers = set(numbers))` Which of the following dictionary comprehensions will create a dictionary containing the frequencies of each distinct number? Try it with the following: `numbers = [6, 1, 5, 3, 1, 2, 6, 6, 3, 6]`
    - [x] (a) `number_frequencies = { number:numbers.count(number) for number in distinct_numbers }`
    - [ ] (b) `number_frequencies = { number:number.count(numbers) for number in distinct_numbers }`
    - [ ] (c) `number_frequencies = { number:numbers.count(distinct_numbers) for number in numbers }`
    - [ ] (d) `number_frequencies = { number:distinct_numbers.count(number) for number in numbers }`

    The correct answer is: `number_frequencies = { number:numbers.count(number) for number in distinct_numbers }`

15. Which of the following will provide the _mode_ of the **`numbers`** list (the most common number)? (Assume there's only a single mode)
    - [ ] (a) `max(number_frequencies.keys())`
    - [ ] (b) `max(number_frequencies.values())`
    - [x] (c) `max(number_frequencies,key=number_frequencies.get)`
    - [ ] (d) `max(number_frequencies)`

    The correct answer is: `max(number_frequencies,key=number_frequencies.get)`

16. For a **date** object `**end_date**` which of the following is the correct code to return a date string in the format dd/mm/yyyy? Hint: To try this in the interactive interpreter, import the **`datetime`** module and create a **date** object as follows: `import datetime` `end_date = datetime.date(2026,12,31)`
    - [ ] (a) `end_date.strptime("%d/%m/%Y")`
    - [x] (b) `end_date.strftime("%d/%m/%Y")`
    - [ ] (c) `end_date.isoformat()`

    The correct answer is: `end_date.strftime("%d/%m/%Y")`

17. Which of the following is the correct code to generate a `datetime` object from the string "3/17/2026" which represents a date in US format?
    - [ ] (a) `datetime.datetime.strptime("3/17/2026", "%d/%m/%Y")`
    - [x] (b) `datetime.datetime.strptime("3/17/2026", "%m/%d/%Y")`
    - [ ] (c) `datetime.datetime.fromisoformat("3/17/2026")`
    - [ ] (d) `datetime.datetime.fromisoformat("17/3/2026")`

    The correct answer is: `datetime.datetime.strptime("3/17/2026", "%m/%d/%Y")`

18. A log file records the date and time of a log entry as "Fri Nov 07 14:32:57 GMT 2025". Which of the following is the correct format string to allow a **`datetime`** object to be generated from it? Hint: To try this in the interactive interpreter, import the **`datetime`** module and create a **date** object as follows: `import datetime` `end_date = datetime.datetime.strptime("Fri Nov 07 14:32:57 GMT 2025", format_string)` where you replace

    format_string

    with one of the possible answers.
    - [ ] (a) `"%a %b %d %H:%M:%S %z %Y"`
    - [x] (b) `"%a %b %d %H:%M:%S %Z %Y"`
    - [ ] (c) `"%a %b %D %H:%M:%S %Z %Y"`
    - [ ] (d) `"%A %B %d %H:%M:%S %Z %Y"`

    The correct answer is: `"%a %b %d %H:%M:%S %Z %Y"`

19. Which of the following is **_not_** the correct time difference between 9am on Monday 3rd November 2025 and 11.59pm on New Year's Eve 2025? Hint: Create two `datetime` objects and subtract them; this results in a `timedelta` object.
    - [ ] (a) 58 days, 14:59:00
    - [ ] (b) 58 days, 53940 seconds
    - [x] (c) 58 days, 23:59:00

    The correct answer is: 58 days, 23:59:00

20. Starting with a `**datetime**` object representing midnight on New Year's Eve 2025 (the start of the 2026 new year, i.e. 00:00 on New Year's Day), what **`datetime`** object will result in adding on 1 week, 2 days, 3 hours, 4 minutes and 5 seconds?
    - [ ] (a) `datetime.datetime(2026, 1, 1, 0, 5, 2, 4003)`
    - [x] (b) `datetime.datetime(2026, 1, 10, 3, 4, 5)`
    - [ ] (c) `datetime.datetime(2026, 1, 10, 5, 4, 3)`
    - [ ] (d) `datetime.datetime(2026, 1, 9, 3, 4, 5)`

    The correct answer is: `datetime.datetime(2026, 1, 10, 3, 4, 5)`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
