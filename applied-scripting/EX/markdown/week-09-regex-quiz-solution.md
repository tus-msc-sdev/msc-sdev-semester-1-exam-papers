# Regular expressions: Solution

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

[q-link]: <week-09-regex-quiz-paper.md>
[s-link]: <week-09-regex-quiz-solution.md>
[m-link]: <https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928498>

---

> [!NOTE]
> Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.

1. The regex `^[a-z][-a-z0-9_]*$` represents valid usernames in Debian. Which of the following will match the regex?
   - [ ] (a) `1_spartacus_here`
   - [ ] (b) `i_am_Sparatacus`
   - [ ] (c) `i'm_sparatacus`
   - [x] (d) `i_am_sparatacus`

2. The regex `^[a-z][-a-z0-9_]*$` represents valid usernames in Debian. Which of the following will **_not_** match the regex?
   - [x] (a) `i_am_groot.`
   - [ ] (b) `i`
   - [ ] (c) `i_am_3rd_groot`
   - [ ] (d) `groot-1-am`

3. The regex `^[a-zA-Z_$][a-zA-Z0-9_$]*$` represents valid variable names in Java Script. Which of the following will match the regex?
   - [x] (a) `$is_this_valid`
   - [ ] (b) `is_this_valid?`
   - [ ] (c) `1_is_valid`
   - [ ] (d) `this-is-valid`

4. The regex `^[a-zA-Z_$][a-zA-Z0-9_$]*$` represents valid variable names in Java Script. Which of the following will not match the regex?
   - [x] (a) `4ever`
   - [ ] (b) `$`
   - [ ] (c) `$4ever`
   - [ ] (d) `$4ever$`

5. A variable name can only consist of letters, numbers and underscores. What is the correct regex to represent this? There are 2 correct answers, you just need to select one of them.
   - [ ] (a) `^\w*$`
   - [x] (b) `^\w+$`
   - [ ] (c) `^[a-zA-Z0-9_]+$`
   - [ ] (d) `^[a-zA-Z0-9_]*$`

6. A variable name in Python can only consist of letters, numbers and underscores and cannot start with a number. What is the correct regex to represent this?
   - [ ] (a) `^\w\w\*$`
   - [ ] (b) `^[^0-9][a-zA-Z0-9_]*$`
   - [ ] (c) `^[0-9][a-zA-Z0-9_]*$`
   - [x] (d) `^[a-zA-Z_][a-zA-Z0-9_]*$`

7. Which of the following is the correct regex to represent a decimal number, such as 6.25 or 3.0?
   - [x] (a) `^\d+\.\d+$`
   - [ ] (b) `^\d*\.\d*$`
   - [ ] (c) `^\d+\.\d*$`
   - [ ] (d) `^\d+.\d+$`

8. Which of the following is the correct regex to represent a decimal number, where no unnecessary zeros are displayed to the right of the decimal point, e.g. 6.25 or 3?
   - [x] (a) `^\d+(\.\d+)?$`
   - [ ] (b) `^\d+(\.\d+)$`
   - [ ] (c) `^\d+\.\d+?$`
   - [ ] (d) `^\d+(\.\d+)*$`

9. Which of the following is the correct regex to represent an amount of money in US Dollars, in the form **$xyz.dd**?
   - [x] (a) `^\$\d+\.\d+$`
   - [ ] (b) `^$\d+.\d+$`
   - [ ] (c) `^$\d+\.\d+$`
   - [ ] (d) `^\$\d*\.\d*$`

10. Which of the following is the correct regex to represent an amount of money in US Dollars, in the form **$xyz.dd** or **$xyz**?
    - [x] (a) `^\$\d+(\.\d+)?$`
    - [ ] (b) `^\$\d+\(.\d+)*$`
    - [ ] (c) `^\$\d+(\.\d+)+$`
    - [ ] (d) `^\$\d+\.(\d+)?$`

11. What is the following is the correct regex to represent a date in ISO format **yyyy-mm-dd** with zero-padding, 2021-22-19 or 2022-01-08?
    - [ ] (a) `^\d*-\d*-\d*$`
    - [ ] (b) `^\d+-\d+-\d+$`
    - [x] (c) `^\d{4}-\d{2}-\d{2}$`
    - [ ] (d) `^\d-\d-\d$`

12. What is the correct regex to represent a date in the format **dd/mm/yyyy**, without zero-padding, e.g. 19/11/2021 or 8/1/2022?
    - [ ] (a) `^\d{,2}/\d{,2}/\d{4}$`
    - [ ] (b) `^\d{2}/\d{2}/\d{4}$`
    - [x] (c) `^\d{1,2}/\d{1,2}/\d{4}$`
    - [ ] (d) `^\d{1,2}/\d{1,2}/\d{1,4}$`

13. A Python program needs to validate user input to check if it is a valid username using the regex `^[a-z][-a-z0-9_]*$` Which of the following is the correct code to do this?
    - [ ] (a) `re.match("[a-z][-a-z0-9_]*", username)`
    - [ ] (b) `re.search("[a-z][-a-z0-9_]*", username)`
    - [ ] (c) `re.findall("[a-z][-a-z0-9_]*", username)`
    - [x] (d) `re.fullmatch("[a-z][-a-z0-9_]*", username)`

14. A Python program has read in the contents of a file and needs to extract all valid usernames from it. Which of the following is the correct code to do this?
    - [ ] (a) `re.match("[a-z][-a-z0-9_]*", contents)`
    - [ ] (b) `re.search("[a-z][-a-z0-9_]*", contents)`
    - [x] (c) `re.findall("[a-z][-a-z0-9_]*", contents)`
    - [ ] (d) `re.fullmatch("[a-z][-a-z0-9_]*", contents)`

15. A Python program has compiled the regex `[a-z][-a-z0-9_]*` using the code `regex = re.compile("[a-z][-a-z0-9_]*")` The program is processing each line of a file, and needs to find the first valid username on the line. What is the correct code to do this?
    - [ ] (a) `re.fullmatch(regex, line)`
    - [ ] (b) `re.match(regex, line)`
    - [x] (c) `re.search(regex, line)`
    - [ ] (d) `re.findall(regex, line)`

16. Each log file of a webserver log file contains the client's IP address, the date and time and the file accessed, e.g. **83.149.9.216 - - [17/Apr/2015:10:05:03 +0000] "GET /presentations/logstash-monitorama-2013/images/kibana-search.png HTTP/1.1"** A Python program uses a regular expression to capture the IP address and the date separately: `regex = re.compile(r"((?:\d{1,3}\.){3}\d{1,3}) - - \[(\d{1,2}/[A-Z][a-z]{2}/\d{4})")` The regex is applied to each line using: `match = re.search(regex,line)` Which of the following displays the matched string? (there are 2 correct answers, just select one)
    - [ ] (a) `match.group(2)`
    - [x] (b) `match.group(0)`
    - [ ] (c) `match.group(1)`
    - [ ] (d) `match.group()`

17. Following on from question 16, which of the following displays the captured IP address?
    - [x] (a) `match.group(1)`
    - [ ] (b) `match.group()`
    - [ ] (c) `match.group(2)`
    - [ ] (d) `match.group(0)`

18. Following on from question 16, which of the following displays the captured date?
    - [x] (a) `match.group(2)`
    - [ ] (b) `match.group(0)`
    - [ ] (c) `match.group(1)`
    - [ ] (d) `match.group()`

19. Following on from question 16, assuming the line contains a match, what's the result of the code `print(match.group(3))`
    - [ ] (a) Empty String
    - [ ] (b) `None`
    - [ ] (c) The value of `line`
    - [x] (d) `IndexError`

20. Following on from question 16, if the line does not contain a match, what is the result of the line `match = re.search(regex,line)`
    - [ ] (a) match contains the value of `line`
    - [ ] (b) `match` is an empty string
    - [x] (c) `match` is `None`
    - [ ] (d) An exception is generated

---

[🏠 Revision home](../../../README.md) · [📚 Module](../../README.md) · [🧩 Practice index](../README.md) · [Source record](../sources.csv)
