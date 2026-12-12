# Loops: Solution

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

[q-link]: <week-03-loops-quiz-paper.md>
[s-link]: <week-03-loops-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928420>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. A user "aladdin" with password "open\_sesame" is prompted for his/her username and password and they are stored in variables `username` and `password`.  
   What is the correct code to check if the user has entered both correctly?
   - [ ] (a) `if username == "aladdin" or password == "open_sesame":`
   - [x] (b) `if username == "aladdin" and password == "open_sesame":`
   - [ ] (c) `if username = "aladdin" or password = "open_sesame":`
   - [ ] (d) `if username = "aladdin" and password = "open_sesame":`

2. What is the correct code to check if the user has entered an incorrect username or password?
   - [ ] (a) `if username == "aladdin" and password == "open_sesame":`
   - [x] (b) `if username != "aladdin" or password != "open_sesame":`
   - [ ] (c) `if username != "aladdin" and password != "open_sesame":`
   - [ ] (d) `if username == "aladdin" or password == "open_sesame":`

3. What's the correct way to repeat a code block until the correct username and password are entered?
   - [ ] (a) `while username == "aladdin" or password == "open_sesame":`
   - [ ] (b) `while username == "aladdin" and password == "open_sesame":`
   - [x] (c) `while username != "aladdin" or password != "open_sesame":`
   - [ ] (d) `while username != "aladdin" and password != "open_sesame":`

4. The variable `count` is initialised to zero.  
   What's the correct way to use it to repeat a code block 3 times using a `while` loop?
   - [ ] (a) `if count < 3:`
   - [ ] (b) `while count < 4:`
   - [x] (c) `while count < 3:`
   - [ ] (d) `while count <= 3:`

5. What is the effect of the `break` statement within a loop?
   - [ ] (a) It doesn't exist in Python
   - [ ] (b) It terminates the program
   - [ ] (c) It moves program control back to the top of the current loop
   - [x] (d) It terminates the current loop and moves program control to the next statement after the loop

6. What is the effect of an `else` attached to a `while` loop block, e.g.  
 `while condition:       _some code_   else:       _more code_`
   - [ ] (a) The code associated with the `else` is executed _instead of_ the `while` loop
   - [ ] (b) It's not valid
   - [ ] (c) The code associated with the else is _always_ executed after the `while` loop has completed
   - [x] (d) The code associated with the else is executed _after_ the `while` loop has completed, unless the loop was terminated with a `break` statement

7. The variable `play_again` stores a boolean value (`True` or `False`). The program needs to repeat a block of code as long as the value of `play_again` is `True`.  
   Which of the following statements is **_not_** logically correct for this purpose?
   - [x] (a) `while not play_again:`
   - [ ] (b) `while play_again == True:`
   - [ ] (c) `while not play_again == False:`
   - [ ] (d) `while play_again:`

8. An _infinite_ loop repeats a block of code indefinitely (until or unless a statement in the loop block instructs it to stop).  
   What is the correct way to implement an infinite loop in Python?
   - [x] (a) `while True:`
   - [ ] (b) `while true:`
   - [ ] (c) `while False:`
   - [ ] (d) `while:`

9. The variable `point` stores an integer.  
   Which of the following statements is the correct way to repeat a block of code until the value of `total` is equal to `point`:
   - [ ] (a) `if total != point:`
   - [ ] (b) `if total == point:`
   - [x] (c) `while total != point:`
   - [ ] (d) `while total == point:`

10. Which of the following statements is the correct way to repeat a block of code until the value of `total` is equal to the value of `point` or the value of `total` is equal to 7:
    - [ ] (a) `while total == 7 or total == point:`
    - [ ] (b) `if total != 7 and total != point:`
    - [x] (c) `while total != 7 and total != point:`
    - [ ] (d) `while total != 7 or total != point:`

11. A block of code needs to be repeated 5 times.  
    What is the correct code to do this using a `for` loop?
    - [ ] (a) `for i in range(6):`
    - [ ] (b) `for i in range(4):`
    - [ ] (c) `for (int i=0; i<5; i++)`
    - [x] (d) `for i in range(5):`

12. What is the value of the variable `i` after the following `for` loop has completed?  
    `for i in range(10):      print(i)`
    - [x] (a) 9
    - [ ] (b) 10
    - [ ] (c) 11
    - [ ] (d) None

13. What is the last line of output display from the following section of code?  
    `for i in range(10):       print(i)   else:      print("Finished")`
    - [ ] (a) Error
    - [ ] (b) 9
    - [x] (c) Finished
    - [ ] (d) 10

14. The variable `variable_name` contains a string.  
    What is the correct `for` loop statement to process each character of the string, one at a time?
    - [ ] (a) `for character: variable_name`
    - [ ] (b) `for i=0; i < len(variable_name); i++`
    - [ ] (c) `foreach character in variable_name:`
    - [x] (d) `for character in variable_name:`

15. A variable name can only consist of letters, numbers (digits) and the underscore character \_  
    The variable `character` stores a single character. What is the correct code to check for a _valid_ character?
    - [x] (a) `if character.isalnum() or character == "_":`
    - [ ] (b) `if not character.isalnum() and character == "_":`
    - [ ] (c) `if character.isalnum() and character == "_":`
    - [ ] (d) `if not character.isalnum() or character == "_":`

16. A variable name can only consist of letters, numbers (digits) and the underscore character \_  
    The variable `character` stores a single character. What is the correct code to check for an _invalid_ character?
    - [ ] (a) `if not character.isalnum() or character == "_":`
    - [x] (b) `if not character.isalnum() and character != "_":`
    - [ ] (c) `if not character.isalnum() or character != "_":`
    - [ ] (d) `if not character.isalnum() and character == "_":`

17. The variable `character` contains a single character. What is the correct code to check if the character is a lowercase letter?
    - [ ] (a) `if character.lower()`:
    - [x] (b) `if character.islower()`:
    - [ ] (c) `if character.isalnum()`:
    - [ ] (d) `if character.isalpha()`:

18. What is the correct way to import the variable `ascii_lowercase` from the module `string`?
    - [x] (a) `from string import ascii_lowercase`
    - [ ] (b) `import string.ascii_lowercase`
    - [ ] (c) `from ascii_lowercase import string`
    - [ ] (d) `import ascii_lowercase from string`

19. The string `ascii_lowercase` contains the letters of the alphabet in lowercase, i.e. "abcdefg...xyz".  
    Assuming the variable `character` contains a lowercase letter, the program needs to determine the position of the letter in the alphabet.  
    Which of the following is **_not_** the correct statement to do this?
    - [x] (a) `index = ascii_lowercase.count(character)`
    - [ ] (b) `index = ascii_lowercase.find(character)`
    - [ ] (c) `index = ascii_lowercase.index(character)`

20. The variable `index` stores an integer representing the position of a letter in the alphabet, where index 0 corresponds to a, index 1 is b, and so on.  
    Which of the following provides the letter at the opposite end of the alphabet, i.e. a -> z, b -> y, c -> x, ..., z -> a?
    - [ ] (a) `ascii_lowercase[index]`
    - [ ] (b) `ascii_lowercase[index-25]`
    - [x] (c) `ascii_lowercase[25-index]`
    - [ ] (d) `ascii_lowercase[26-index]`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
