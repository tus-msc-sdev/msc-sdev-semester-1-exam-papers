# Lists, tuples and sets: Solution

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

[q-link]: <week-05-data-structures-quiz-paper.md>
[s-link]: <week-05-data-structures-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928439>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. Which of the following is **_not_** a valid way to create an empty list and assign it to the variable `**my_numbers**`?
   - [ ] (a) `my_numbers = list()`
   - [x] (b) `my_numbers = new list()`
   - [ ] (c) `my_numbers = []`

   The correct answer is: `my_numbers = new list()`

2. Which of the following is the correct code to repeat a loop as long as there are less than 6 items in the `**my_numbers**` list?
   - [ ] (a) `for number in my_numbers:`
   - [ ] (b) `if len(my_numbers) < 6:`
   - [x] (c) `while len(my_numbers) < 6:`
   - [ ] (d) `while len(my_numbers) <= 6:`

   The correct answer is: `while len(my_numbers) < 6:`

3. Which of the following is the the correct code to check if the value of the variable **`number`** is in the `**my_numbers**` list?
   - [x] (a) `if number in my_numbers:`
   - [ ] (b) `if number not in my_numbers:`
   - [ ] (c) `if my_numbers.contains(number):`
   - [ ] (d) `if not number in my_numbers:`

   The correct answer is: `if number in my_numbers:`

4. What is the correct code to add a **`number`** to the end of the `**my_numbers**` list?
   - [x] (a) `my_numbers.append(number)`
   - [ ] (b) `my_numbers = my_numbers + number`
   - [ ] (c) `my_numbers += number`
   - [ ] (d) `my_numbers.add(number)`

   The correct answer is: `my_numbers.append(number)`

5. What is the correct code to return a sorted copy of the `**my_numbers**` list?
   - [ ] (a) `sort(my_numbers)`
   - [ ] (b) `my_numbers.sort()`
   - [ ] (c) `my_numbers.sorted()`
   - [x] (d) `sorted(my_numbers)`

   The correct answer is: `sorted(my_numbers)`

6. What is the correct code to sort the my_numbers list _in place_?
   - [ ] (a) `sort(my_numbers)`
   - [x] (b) `my_numbers.sort()`
   - [ ] (c) `sorted(my_numbers)`
   - [ ] (d) `my_numbers.sorted()`

   The correct answer is: `my_numbers.sort()`

7. What is the correct code to create a list **`all_numbers`** containing all the numbers from 1 to 47, inclusive?
   - [x] (a) `all_numbers = list(range(1,48))`
   - [ ] (b) `all_numbers = list(range(47))`
   - [ ] (c) `all_numbers = range(1,48)`
   - [ ] (d) `all_numbers = range(47)`

   The correct answer is: `all_numbers = list(range(1,48))`

8. The `**choice**` method from the module **`random`** can randomly select an item from a sequence. Assuming that `**choice**` has been imported from **`random`**, what is the correct code to randomly select a number from the **`all_numbers`** list?
   - [x] (a) `choice(all_numbers)`
   - [ ] (b) `all_numbers.choice()`
   - [ ] (c) `all_numbers(choice)`
   - [ ] (d) `choice.all_numbers()`

   The correct answer is: `choice(all_numbers)`

9. What is the correct code to determine the location of the value of the variable `**random_number**` in the `**all_numbers**` list?
   - [x] (a) `all_numbers.index(random_number)`
   - [ ] (b) `random_number.index(all_numbers)`
   - [ ] (c) `all_numbers.find(random_number)`
   - [ ] (d) `random_number.find(all_numbers)`

   The correct answer is: `all_numbers.index(random_number)`

10. What is the correct code to remove the value of the variable `**random_number**` at location **`index`** from the `**all_numbers**` list and store it in the variable **`new_number`**?
    - [ ] (a) `new_number = all_numbers.pop(random_number)`
    - [ ] (b) `new_number = all_numbers.remove(random_number)`
    - [ ] (c) `new_number = all_numbers.remove(index)`
    - [x] (d) `new_number = all_numbers.pop(index)`

    The correct answer is: `new_number = all_numbers.pop(index)`

11. The `**shuffle**` method from the module **`random`** can randomly shuffle the order of the items in a sequence. Assuming that `**shuffle**` has been imported from **`random`**, what is the correct code to randomly shuffle the `**all_numbers**` list?
    - [ ] (a) `all_numbers.shuffle()`
    - [ ] (b) `shuffle.all_numbers()`
    - [x] (c) `shuffle(all_numbers)`
    - [ ] (d) `all_numbers(shuffle)`

    The correct answer is: `shuffle(all_numbers)`

12. What is the correct code to get the first 6 values from the **`all_numbers`** list?
    - [ ] (a) `all_numbers[6:]`
    - [ ] (b) `all_numbers[5:]`
    - [ ] (c) `all_numbers[:5]`
    - [x] (d) `all_numbers[:6]`

    The correct answer is: `all_numbers[:6]`

13. What is the correct code to create a list `**frequencies**` containing 26 elements, each of which is assigned to zero?
    - [ ] (a) `frequencies = list[26]`
    - [ ] (b) `frequencies = list(26)`
    - [x] (c) `frequencies = [0] * 26`
    - [ ] (d) `frequencies = [26]`

    The correct answer is: `frequencies = [0] * 26`

14. **`ascii_lowercase`** is provided by the module `**string**`. It contains the letters of the alphabet in lowercase, `"abcdefg...xyz"`. What is the correct code to find and return the index of a letter in the lowercase alphabet?
    - [x] (a) `index = ascii_lowercase.find(letter)`
    - [ ] (b) `index = ascii_lowercase.letter(find)`
    - [ ] (c) `index = find.ascii_lowercase(letter)`
    - [ ] (d) `index = letter.find(ascii_lowercase)`

    The correct answer is: `index = ascii_lowercase.find(letter)`

15. What is the correct code to increase by 1 the value in the `frequencies` list at an index specified by the variable `index`?
    - [ ] (a) `frequencies[index]++`
    - [ ] (b) `frequencies[index] = 1`
    - [ ] (c) `frequencies[index] =+ 1`
    - [x] (d) `frequencies[index] += 1`

    The correct answer is: `frequencies[index] += 1`

16. The variable `**paragraph**` contains a long piece of text, e.g. in a triple-quoted string: `paragraph = '''In a hole in the ground there lived a hobbit. Not a nasty, dirty, wet hole, filled with the ends of worms and an oozy smell, nor yet a dry, bare, sandy hole with nothing in it to sit down on or to eat: it was a hobbit-hole, and that means comfort.'''` Which of the following is the correct code to create a list of the frequencies of each letter in the alphabet in the text contained in `**paragraph**`, using a list comprehension? (i.e. ignoring case, count the numbers of a's, the number of b's and so on).
    - [ ] (a) `[ x for x in ascii_lowercase ]`
    - [ ] (b) `[ ascii_lowercase.count(x) for x in paragraph ]`
    - [x] (c) `[ paragraph.lower().count(x) for x in ascii_lowercase ]`
    - [ ] (d) `[ paragraph.count(x) for x in ascii_lowercase ]`

    The correct answer is: `[ paragraph.lower().count(x) for x in ascii_lowercase ]`

17. Which of the following is the correct code to create a single-element tuple containing the number 1 and assign it to the variable **`begin`**?
    - [ ] (a) `begin = (1)`
    - [ ] (b) `begin = tuple(1)`
    - [x] (c) `begin = (1,)`
    - [ ] (d) `begin = tuple(1,)`

    The correct answer is: `begin = (1,)`

18. The variable `**vowels**` contains a tuple of single characters ("a", "e", "i", "o", "u"). Assume that the module `**random**` has been imported. Which of the following is valid code to use with the **`vowels`** tuple?
    - [ ] (a) `random.shuffle(vowels)`
    - [ ] (b) `vowels.reverse()`
    - [ ] (c) `vowels.sort()`
    - [x] (d) `random.choice(vowels)`

    The correct answer is: `random.choice(vowels)`

19. The variable `**unique**` contains a **_set_** of single characters `{"a", "e", "i", "o", "u"}` What is the correct code to add the string `"y"` to **`unique`**?
    - [ ] (a) `unique.insert("y")`
    - [ ] (b) `unique.append("y")`
    - [x] (c) `unique.add("y")`
    - [ ] (d) `unique += "y"`

    The correct answer is: `unique.add("y")`

20. The variable **`paragraph`** contains a long piece of text, e.g. in a triple-quoted string: `paragraph = '''In a hole in the ground there lived a hobbit. Not a nasty, dirty, wet hole, filled with the ends of worms and an oozy smell, nor yet a dry, bare, sandy hole with nothing in it to sit down on or to eat: it was a hobbit-hole, and that means comfort.'''` Which of the following is the correct code to create a list `**contents**` containing the unique characters in **`paragraph`**?
    - [ ] (a) `contents = list(paragraph)`
    - [x] (b) `contents = list(set(paragraph))`
    - [ ] (c) `contents = set(list(paragraph))`
    - [ ] (d) `contents = set(paragraph)`

    The correct answer is: `contents = list(set(paragraph))`

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
