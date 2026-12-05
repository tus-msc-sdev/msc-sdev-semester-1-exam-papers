# Exceptions and file I/O: Solution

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

[q-link]: <week-06-files-exceptions-quiz-paper.md>
[s-link]: <week-06-files-exceptions-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928450>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. The following code is used to receive input from a user: `mark = int(input("Enter your overall mark: "))` What is the outcome if the user enters 79.5 as their input?
   - [x] (a) `ValueError`
   - [ ] (b) The variable `mark` stores the value 79.5
   - [ ] (c) The variable `mark` stores the value 80
   - [ ] (d) The variable `mark` stores the value 79

   The correct answer is: `ValueError`

2. The variable `**result**` contains the string "90%". What is the effect of the following code: `result = float(result)`
   - [ ] (a) The variable `result` stores the value 90%
   - [ ] (b) The variable `result` stores the value 90.0
   - [x] (c) `ValueError`
   - [ ] (d) `NameError`

   The correct answer is: `ValueError`

3. The variable `**amount**` contains a string representing an amount of money, which may or may not include a dollar sign $ at the start, e.g. "$29.99" or "29.99". Which of the following is the correct way to convert the value stored in `**amount**` into a decimal number?
   - [x] (a) `float(amount.lstrip("$"))`
   - [ ] (b) `float(amount[1:])`
   - [ ] (c) `float(amount.rstrip("$"))`
   - [ ] (d) `float(amount.split("$"))`

   The correct answer is: `float(amount.lstrip("$"))`

4. The variable **results** is intended to contain a list of the marks for a particular student.

   What is the outcome of the following code if the list is empty? `len(results)`
   - [ ] (a) `ValueError`
   - [x] (b) It returns the value 0
   - [ ] (c) `IndexError`
   - [ ] (d) `None`

   The correct answer is: It returns the value 0

5. The variable **results** is intended to contain a list of the marks for a particular student.

   What is the outcome of the following code if the list is empty? `sum(results)`
   - [ ] (a) `IndexError`
   - [ ] (b) `None`
   - [x] (c) It returns the value 0
   - [ ] (d) `ValueError`

   The correct answer is: It returns the value 0

6. The variable **results** is intended to contain a list of the marks for a particular student.

   What is the outcome of the following code if the list is empty? `print("Mark for subject 1:", results[0])`
   - [ ] (a) `ValueError`
   - [ ] (b) `None`
   - [ ] (c) 0
   - [x] (d) `IndexError`

   The correct answer is: `IndexError`

7. The following code is used to calculate the mean of a list of numbers stored in `**results**`: `mean = sum(results)/len(results)` If the `****results****` list is empty, what is the effect of the code?
   - [x] (a) `ZeroDivisionError`
   - [ ] (b) `ValueError`
   - [ ] (c) `NameError`
   - [ ] (d) The value of `mean` is zero

   The correct answer is: `ZeroDivisionError`

8. The variable `ppsn_alphabet` contains the value `"WABCDEFGHIJKLMNOPQRSTUV"`

   What is the effect of the following code? `ppsn_alphabet.index("X")`
   - [ ] (a) It returns -1
   - [ ] (b) `IndexError`
   - [ ] (c) It returns `None`
   - [x] (d) `ValueError`

   The correct answer is: `ValueError`

9. The variable `ppsn_alphabet` contains the value `"WABCDEFGHIJKLMNOPQRSTUV"`

   What is the result of the following code? `letter_index = ppsn_alphabet.find("X")` `print(ppsn_alphabet[letter_index])`
   - [ ] (a) `None`
   - [x] (b) V
   - [ ] (c) `ValueError`
   - [ ] (d) `IndexError`

   The correct answer is: V

10. Which of the following is **_not_** the correct code to open a file for reading?
    - [x] (a) `with open(filename, "w") as data_file:`
    - [ ] (b) `with open(filename, "r") as data_file:`
    - [ ] (c) `with open(filename) as data_file:`

    The correct answer is: `with open(filename, "w") as data_file:`

11. Which of the following is the correct code to open a file for writing, replacing any existing contents?
    - [ ] (a) `with open(filename, "a") as output_file:`
    - [x] (b) `with open(filename, "w") as output_file:`
    - [ ] (c) `with open(filename) as output_file:`
    - [ ] (d) `with open(filename, "r") as output_file:`

    The correct answer is: `with open(filename, "w") as output_file:`

12. A program uses a `**try**` statement to open a file. What is the correct code to deal with an exception where the specified file does not exist?
    - [ ] (a) `catch FileNotFoundError:`
    - [x] (b) `except FileNotFoundError:`
    - [ ] (c) `catch NameError:`
    - [ ] (d) `except NameError:`

    The correct answer is: `except FileNotFoundError:`

13. A program uses a `**try**` statement to open a file specified by the variable **`filename`**. What exception is produced if the value of `**filename**` is actually a directory (folder)? Update: It turns out that the exception generated in this situation depends on the OS your Python is runnign on. I have adjusted the question to reflect this (i.e. there are now mutiple correct answers, but you only need to select 1).
    - [ ] (a) `FileNotFoundError`
    - [x] (b) `IsADirectoryError`
    - [ ] (c) `NameError`
    - [ ] (d) `PermissionError`

    The correct answers are: `FileNotFoundError`, `IsADirectoryError`, `PermissionError`

14. The variable **data_file** is a file handle for a file which has been opened with read access.

    What is the outcome of the following code? `data_file.write("Final Results")`
    - [ ] (a) `PermissionError`
    - [ ] (b) "Final Results" is written to the file
    - [x] (c) `io.UnsupportedOperation`
    - [ ] (d) `ValueError`

    The correct answer is: `io.UnsupportedOperation`

15. The variable **data_file** is a file handle for a file which was been opened with write access and then closed.

    What is the outcome of the following code? `data_file.write("Final Results")`
    - [ ] (a) `io.UnsupportedOperation`
    - [ ] (b) "Final Results" is written to the file
    - [x] (c) `ValueError`
    - [ ] (d) `PermissionError`

    The correct answer is: `ValueError`

16. The variable **data_file** is a file handle for a file which was been opened with read access. Which of the following is the correct code to read each line of **data_file** one line at a time?
    - [ ] (a) `contents = data_file.read()`
    - [ ] (b) `contents = data_file.read(1)`
    - [x] (c) `for line in data_file:`
    - [ ] (d) `contents = data_file.readlines()`

    The correct answer is: `for line in data_file:`

17. The variable **data_file** is a file handle for a file which was been opened with read access and is being read one line at a time, with each line being stored in the variable **line**. The current value of **line** is "Joe Bloggs,A00654321,80.5,77.5" After the following code is executed `name,student_id,ai,cdd = line.split(",")` what is the value of `**cdd**`?
    - [x] (a) The string "77.5"
    - [ ] (b) The decimal number 77.5
    - [ ] (c) The decimal number 80.5
    - [ ] (d) The string "80.5,77.5"

    The correct answer is: The string "77.5"

18. The variable **data_file** is a file handle for a file which was been opened with read access and is being read one line at a time, with each line being stored in the variable **line**. The current value of **line** is "Joe Bloggs,A00654321,80.5,77.5" What is the effect of the following code: `name,student_id,results = line.split(",")`
    - [ ] (a) `NameError`
    - [x] (b) `ValueError`
    - [ ] (c) `IOError`
    - [ ] (d) No exception

    The correct answer is: `ValueError`

19. The variable **data_file** is a file handle for a file which was been opened with read access and is being read one line at a time, with each line being stored in the variable **line**. The current value of **line** is "Joe Bloggs,A00654321,80.5,77.5" What is the effect of the following code: `name,student_id,results = line.split(",",maxsplit=3)`
    - [ ] (a) `NameError`
    - [ ] (b) No exception
    - [ ] (c) `IOError`
    - [x] (d) `ValueError`

    The correct answer is: `ValueError`

20. The variable **data_file** is a file handle for a file which was been opened with read access and is being read one line at a time, with each line being stored in the variable **line**. The current value of **line** is "Joe Bloggs,A00654321,80.5,77.5" After the following code is executed `name,student_id,results = line.split(",", maxsplit=2)` what is the value of `**results**`?
    - [ ] (a) The list [80.5,77.5]
    - [x] (b) The string "80.5,77.5"
    - [ ] (c) The string "77.5"
    - [ ] (d) The tuple (80.5,77.5)

    The correct answer is: The string "80.5,77.5"

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
