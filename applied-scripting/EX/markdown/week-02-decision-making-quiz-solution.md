# Decision making: Solution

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

[q-link]: <week-02-decision-making-quiz-paper.md>
[s-link]: <week-02-decision-making-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928410>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. If `download_time` stores the value 54.33, what is the result of the following condition `download_time < 60`
   - [x] (a) `True`
   - [ ] (b) Error
   - [ ] (c) `False`
   - [ ] (d) `None`

   The correct answer is: `True`

2. If `download_time` stores the value 60, what is the result of the following condition `download_time < 60`
   - [ ] (a) `True`
   - [ ] (b) `None`
   - [x] (c) `False`
   - [ ] (d) Error

   The correct answer is: `False`

3. The variables `amount_used` and `total_disk_space` store decimal values. Which of the following is the correct statement (in Python!) to check if the `amount_used` is greater than the `total_disk_space`?
   - [ ] (a) `if (amount_used > total_disk_space)`
   - [ ] (b) `if amount_used < total_disk_space:`
   - [x] (c) `if amount_used > total_disk_space:`
   - [ ] (d) `if (amount_used < total_disk_space)`

   The correct answer is: `if amount_used > total_disk_space:`

4. Which of the following is the correct statement (in Python!) to check if `percent_free` is equal to zero?
   - [ ] (a) `if (percent_free == 0)`
   - [ ] (b) `if (percent_free = 0)`
   - [ ] (c) `if percent_free = 0:`
   - [x] (d) `if percent_free == 0:`

   The correct answer is: `if percent_free == 0:`

5. A program is determining a message to display based on the percentage of free space. A code block starts with: `if percent_free == 0: print("Warning: System full")` Which of the following code blocks is the correct way (in Python!) to then check if `percent_free` is less than 5?
   - [ ] (a) `elif (percent_free < 5)`
   - [ ] (b) `else if percent_free < 5:`
   - [ ] (c) `else percent_free < 5:`
   - [ ] (d) `else if (percent_free < 5)`
   - [x] (e) `elif percent_free < 5:`

   The correct answer is: `elif percent_free < 5:`

6. Which of the following code blocks is correct (in Python)?
   - [ ] (a) `elif:` `print("System has sufficient disk space")`
   - [x] (b) `else:` `print("System has sufficient disk space")`
   - [ ] (c) `else {` `print("System has sufficient disk space")` `}`
   - [ ] (d) `else` `print("System has sufficient disk space")`

   The correct answer is: `else:` `print("System has sufficient disk space")`

7. What is the output of `print("Status:", "Yellow" if temperature > 27 else "Green")` when `temperature` is 18?
   - [ ] (a) Yellow
   - [x] (b) Status: Green
   - [ ] (c) Green
   - [ ] (d) Status: Yellow

   The correct answer is: Status: Green

8. The variable `total` stores an integer (whole number). Which of the following if statements is the correct way to check if the total is equal to 7 or 11?
   - [ ] (a) `if total is 7 or 11:`
   - [x] (b) `if total == 7 or total == 11:`
   - [ ] (c) `if 7 == total == 11:`
   - [ ] (d) `if total == 7 or 11:`

   The correct answer is: `if total == 7 or total == 11:`

9. Which of the following statements is the correct way to then check if the `total` is equal to 2, 3 or 12:
   - [ ] (a) `if total is 2, 3 or 12:`
   - [ ] (b) `if total == 2 == 3 == 12:`
   - [x] (c) `if total == 2 or total == 3 or total == 12:`
   - [ ] (d) `if total == 2 or 3 or 12:`

   The correct answer is: `if total == 2 or total == 3 or total == 12:`

10. The variable `username` contains a string. What the is correct code to determine the length of the string, that is, the number of characters in the string contained in the `username` variable?
    - [x] (a) `len(username)`
    - [ ] (b) `username.length()`
    - [ ] (c) `username.len()`
    - [ ] (d) `length(username)`

    The correct answer is: `len(username)`

11. A username must have between 4 and 8 characters (inclusive). Which of the following is **_not_** the correct code for a condition to the check if the value of `username` contains a suitable number of characters? Hint: If you find this a bit confusing, try it out in the interactive Python interpreter with different lengths of username, e.g. valid ones like "root", "joseph", "jbloggs" (3 of the answers should return **True**, and the incorrect answer should return **False**), and try invalid usernames such as "joe", "josephbloggs" and again check which answers correctly return **False**)
    - [ ] (a) `not len(username) < 4 and not len(username) > 8`
    - [ ] (b) `4 <= len(username) <=8`
    - [x] (c) `len(username) >= 4 or len(username) <= 8`
    - [ ] (d) `len(username) >=4 and len(username) <= 8`

    The correct answer is: `len(username) >= 4 or len(username) <= 8`

12. A username must have between 4 and 8 characters (inclusive). Which of the following is the **_Pythonic_** code for a condition to the check if the value of `username` contains a suitable number of characters?
    - [x] (a) `4 <= len(username) <=8`
    - [ ] (b) `len(username) >= 4 or len(username) <= 8`
    - [ ] (c) `not len(username) < 4 and not len(username) > 8`
    - [ ] (d) `len(username) >=4 and len(username) <= 8`

    The correct answer is: `4 <= len(username) <=8`

13. The variable `username` contains a string. Assuming that the first character is a letter, which of the following is the correct condition to check if the first character of the string in `username` is a lowercase letter?
    - [ ] (a) `username[0].lower()`
    - [ ] (b) `username[1].lower()`
    - [ ] (c) `username[1].islower()`
    - [x] (d) `username[0].islower()`

    The correct answer is: `username[0].islower()`

14. The variable `username` contains a string. Which of the following is the correct code for a condition to check if all the characters in `username` are alphanumeric (i.e. letters and numbers)?
    - [x] (a) `username.isalnum()`
    - [ ] (b) `username.alnum()`
    - [ ] (c) `username.isalpha()`
    - [ ] (d) `username.alpha()`

    The correct answer is: `username.isalnum()`

15. A username is valid if

    - it has between 4 and 8 characters, inclusive
    - and the first character is a lowercase letter
    - and all the characters are alphanumeric

    Which of the following combined conditions is the correct code to validate a username based on the above rules?
    - [ ] (a) `4 >= len(username) <= 8 or not username[0].islower() or not username.isalnum()`
    - [ ] (b) `4 >= len(username) <= 8 and not username[0].islower() and not username.isalnum()`
    - [ ] (c) `4 <= len(username) <= 8 or username[0].islower() or username.isalnum()`
    - [x] (d) `4 <= len(username) <= 8 and username[0].islower() and username.isalnum()`

    The correct answer is: `4 <= len(username) <= 8 and username[0].islower() and username.isalnum()`

16. What is the output from the following code? `attendance = 0 if attendance: print("Students attended class") else: print("No students attended class")`
    - [ ] (a) Students attended class
    - [ ] (b) Empty string
    - [ ] (c) Syntax error
    - [x] (d) No students attended class

    The correct answer is: No students attended class

17. What is the output from the following code? `value = 10 if value > 5: if value < 15: print("In range") else: print("Too high") else: print("Too low")`
    - [ ] (a) Too high
    - [ ] (b) Too low
    - [x] (c) In range
    - [ ] (d) Nothing

    The correct answer is: In range

18. Which of the following statements about the `match-case` structure is correct?
    - [ ] (a) The subject can only be a variable, and patterns cannot include multiple alternatives
    - [x] (b) The subject can be any expression, and patterns can include literals, variables, sequence patterns, or wildcards
    - [ ] (c) The subject must always be an integer, and patterns can only be integer literals
    - [ ] (d) The subject can be any expression, but patterns must always be simple constants

    The correct answer is: The subject can be any expression, and patterns can include literals, variables, sequence patterns, or wildcards

19. What is the output from the following code?

    `greeting = "hello" match greeting: case "hi": print("Hi") case "Hello": print("Hello") case "HELLO": print("HELLO") case _: print("Other")`
    - [ ] (a) Hi
    - [ ] (b) Hello
    - [x] (c) Other
    - [ ] (d) HELLO

    The correct answer is: Other

20. Assuming `connected` contains a boolean value, which of the following is the most Pythonic way to rewrite the following code? `if connected == False: print("Failed to connect")`
    - [ ] (a) `if bool(connected) == False: print("Failed to connect")`
    - [ ] (b) `if connected is False: print("Failed to connect")`
    - [ ] (c) `if connected not True: print("Failed to connect")`
    - [x] (d) `if not connected: print("Failed to connect")`

    The correct answer is: `if not connected: print("Failed to connect")`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
