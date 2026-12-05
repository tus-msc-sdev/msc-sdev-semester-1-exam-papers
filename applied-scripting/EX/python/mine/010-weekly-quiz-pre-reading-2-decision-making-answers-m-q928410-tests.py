"""
Quiz test program.

Reads the quiz markdown file (QUIZ_FILE), prints each question with its
options, then runs the code from the question and from its options and prints
the results, so the marked [x] answer can be checked against real output.

No input is asked for. Every value a test needs comes from the question text,
or is a sample value written next to that test.

If QUIZ_FILE is not next to this script (for example in an online compiler),
the copy of the quiz at the bottom of this file is used instead.

Questions 18 and 19 use match-case, which needs Python 3.10 or newer. On an
older version they report a SyntaxError and the other questions still run.
"""

import contextlib
import io
import re
import textwrap
import warnings

warnings.simplefilter("ignore")  # "total is 7" makes Python print a SyntaxWarning

QUIZ_FILE = "quiz.md"

QUESTION_LINE = re.compile(r"^(\d+)\. (.*)$")
OPTION_LINE = re.compile(r"^\s*- \[([ x])\] \(([a-z])\)\s*(.*)$")
INLINE_CODE = re.compile(r"`([^`]+)`")

# Templates. The code of each option is dropped in where {option} is.
OPTION = "{option}"
IF_ELSE = "{option}\n    print(True)\nelse:\n    print(False)"


# ---------------------------------------------------------------------------
# Reading the markdown
# ---------------------------------------------------------------------------

def segments(lines):
    """Split markdown lines into ("text", line) and ("code", block) items."""
    items, block, in_fence = [], [], False
    for line in lines:
        if line.strip().startswith("```"):
            if in_fence:
                items.append(("code", textwrap.dedent("\n".join(block))))
                block = []
            in_fence = not in_fence
        elif in_fence:
            block.append(line)
        else:
            items.append(("text", line.strip()))
    return items


def plain(text):
    """Remove the markdown decoration from a line of text."""
    for mark in ("`", "**_", "_**", "**"):
        text = text.replace(mark, "")
    return text


class Option:
    """One bullet such as "- [x] (b) `else:`"."""

    def __init__(self, key, correct, text, body):
        blocks = [text_ for kind, text_ in segments(body) if kind == "code"]
        inline = INLINE_CODE.fullmatch(text)
        self.key = key
        self.correct = correct
        self.text = plain(text)
        self.is_block = bool(blocks)
        self.code = blocks[0] if blocks else (inline.group(1) if inline else text)


class Question:
    """A numbered question: its text, its code (if any) and its options."""

    def __init__(self, number, lines):
        self.number = number
        first = next((i for i, line in enumerate(lines) if OPTION_LINE.match(line)), len(lines))
        self.stem = segments(lines[:first])

        raw = []
        for line in lines[first:]:
            found = OPTION_LINE.match(line)
            if found:
                raw.append([found[2], found[1] == "x", found[3], []])
            else:
                raw[-1][3].append(line)
        self.options = [Option(*item) for item in raw]
        self.codes = {option.key: option.code for option in self.options}

        # The code written in the question itself: a fenced block if there is
        # one, otherwise a line that is entirely inline code.
        blocks = [text for kind, text in self.stem if kind == "code"]
        lines_of_code = [
            INLINE_CODE.fullmatch(text).group(1)
            for kind, text in self.stem
            if kind == "text" and INLINE_CODE.fullmatch(text)
        ]
        self.stem_code = (blocks or lines_of_code or [None])[0]

    def describe(self):
        """Print the question and its options."""
        print("=" * 70)
        print(f"QUESTION {self.number}")
        print("=" * 70)
        items = list(self.stem)
        while items and items[-1] == ("text", ""):
            items.pop()
        for kind, text in items:
            if kind == "code":
                for line in text.splitlines():
                    print("    " + line)
            else:
                print(plain(text))
        print()
        for option in self.options:
            mark = "x" if option.correct else " "
            if option.is_block:
                print(f"  [{mark}] ({option.key})")
                for line in option.code.splitlines():
                    print("        " + line)
            else:
                print(f"  [{mark}] ({option.key}) {option.text}")
        print()


def parse_quiz(markdown):
    """Return (title, [Question, ...]) from the quiz markdown."""
    title, raw = "", []
    for line in markdown.splitlines():
        found = QUESTION_LINE.match(line)
        if found:
            raw.append((int(found[1]), [found[2]]))
        elif raw:
            raw[-1][1].append(line)
        elif line.startswith("# ") and not title:
            title = line[2:].strip()
    return title, [Question(number, lines) for number, lines in raw]


def load_quiz():
    """Return (markdown text, where it came from)."""
    try:
        with open(QUIZ_FILE, encoding="utf-8") as f:
            return f.read(), QUIZ_FILE
    except OSError:
        return QUIZ_MARKDOWN, "the copy inside this script"


# ---------------------------------------------------------------------------
# Running code and printing results: the generic part, used by every question
# ---------------------------------------------------------------------------

def describe_error(error):
    message = error.msg if isinstance(error, SyntaxError) else error
    return f"{type(error).__name__}: {message}"


def run_expr(code, **variables):
    """Evaluate an expression. Returns its value, or the error it raises."""
    try:
        return repr(eval(code, dict(variables)))
    except Exception as error:
        return describe_error(error)


def run_code(code, **variables):
    """Run a block of code. Returns what it printed, or the error it raises."""
    printed = io.StringIO()
    try:
        with contextlib.redirect_stdout(printed):
            exec(code, dict(variables))
    except Exception as error:
        return describe_error(error)
    return printed.getvalue().strip() or "(nothing printed)"


def fill(template, code):
    return template.replace("{option}", code)


def short(result):
    """In a table, show "SyntaxError" instead of the whole error message."""
    name, _, _ = result.partition(":")
    return name if name.endswith("Error") else result


def show(label, code, result):
    """Print one piece of code and its result."""
    lines = code.splitlines()
    pad = " " * (len(label) + 3)
    result = str(result).replace("\n", "\n" + pad + "   ")
    if len(lines) == 1:
        print(f"  {label} {lines[0]:<44} -> {result}")
    else:
        print(f"  {label} {lines[0]}")
        for line in lines[1:]:
            print(pad + line)
        print(f"{pad}-> {result}")


def test_stem(q, runner, **variables):
    """Run the code that is written in the question itself."""
    if q.stem_code is None:
        print("  (no code in this question)")
        return
    show("code:", q.stem_code, runner(q.stem_code, **variables))


def test_options(options, runner, template=OPTION, **variables):
    """Run every option with the same variables. One result per option."""
    for key, code in options.items():
        show(f"({key})", code, runner(fill(template, code), **variables))


def test_table(options, runner, cases, template=OPTION, expected=None):
    """Run every option for every case. One row per case, one column per option.

    cases is a list of dicts of variables. expected, if given, is a function
    of those variables that says what the right answer is.
    """
    header = ["case"] + (["expected"] if expected else []) + list(options)
    rows = [header]
    for case in cases:
        row = [", ".join(f"{name}={value!r}" for name, value in case.items())]
        if expected:
            row.append(repr(expected(**case)))
        for code in options.values():
            row.append(short(runner(fill(template, code), **case)))
        rows.append(row)
    widths = [max(len(row[i]) for row in rows) for i in range(len(header))]
    for row in rows:
        print("  " + "  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())


# ---------------------------------------------------------------------------
# The 20 questions. Each one says which runner to use and what values to pass.
# ---------------------------------------------------------------------------

USERNAMES = ("root", "joseph", "jbloggs", "joe", "josephbloggs")


def valid_length(username):
    return 4 <= len(username) <= 8


def valid_username(username):
    return valid_length(username) and username[0].islower() and username.isalnum()


def q1(q):
    test_stem(q, run_expr, download_time=54.33)  # value is in the question


def q2(q):
    test_stem(q, run_expr, download_time=60)  # value is in the question


def q3(q):
    test_options(q.codes, run_code, IF_ELSE, amount_used=75.5, total_disk_space=50.0)


def q4(q):
    test_options(q.codes, run_code, IF_ELSE, percent_free=0)


def q5(q):
    # The code in the question comes first, then each option, then a body.
    template = q.stem_code + "\n{option}\n    print('less than 5 branch ran')"
    test_options(q.codes, run_code, template, percent_free=3)


def q6(q):
    template = (
        "if percent_free == 0:\n"
        "    print('Warning: System full')\n"
        "elif percent_free < 5:\n"
        "    print('Low space')\n"
        "{option}"
    )
    test_options(q.codes, run_code, template, percent_free=50)


def q7(q):
    test_stem(q, run_code, temperature=18)  # value is in the question


def q8(q):
    test_table(q.codes, run_code, [{"total": t} for t in range(2, 13)], IF_ELSE)


def q9(q):
    test_table(q.codes, run_code, [{"total": t} for t in range(2, 13)], IF_ELSE)


def q10(q):
    test_options(q.codes, run_expr, username="joseph")


def q11(q):
    cases = [{"username": name} for name in USERNAMES]
    test_table(q.codes, run_expr, cases, expected=valid_length)


def q12(q):
    cases = [{"username": name} for name in USERNAMES]
    test_table(q.codes, run_expr, cases, expected=valid_length)


def q13(q):
    cases = [{"username": name} for name in ("root", "Root", "rOot", "Abc")]
    test_table(q.codes, run_expr, cases, expected=lambda username: username[0].islower())


def q14(q):
    cases = [{"username": name} for name in ("root123", "root_123", "root", "1234")]
    test_table(
        q.codes, run_expr, cases,
        expected=lambda username: all(c.isalpha() or c.isdigit() for c in username),
    )


def q15(q):
    names = ("joseph", "jbloggs", "j0hn99", "Joseph", "joe", "jo_seph", "josephbloggs", "9lives")
    test_table(q.codes, run_expr, [{"username": name} for name in names], expected=valid_username)


def q16(q):
    test_stem(q, run_code)


def q17(q):
    test_stem(q, run_code)


def q18(q):
    # match-case demos. They are run as text, so this file itself still
    # loads on a Python older than 3.10.
    demos = {
        "1": """
            n = 3
            match n * 2:
                case 2 | 4:
                    print("subject is an expression, literals with |")
                case 6:
                    print("subject is an expression, single literal 6")
                case _:
                    print("wildcard")
        """,
        "2": """
            n = 3
            match (n, n + 1):
                case (0, y):
                    print("sequence pattern with a literal")
                case (x, y):
                    print(f"sequence pattern, captured x = {x}, y = {y}")
        """,
        "3": """
            match "3!":
                case "3!" | "4!":
                    print("subject is a string, not an integer")
        """,
    }
    test_options({key: textwrap.dedent(code).strip() for key, code in demos.items()}, run_code)


def q19(q):
    test_stem(q, run_code)


def q20(q):
    options = {"original": q.stem_code, **q.codes}
    cases = [{"connected": False}, {"connected": True}]
    test_table(options, run_code, cases)


# ---------------------------------------------------------------------------

def main():
    text, source = load_quiz()
    title, questions = parse_quiz(text)
    print(title)
    print(f"(quiz read from {source})")
    print()
    for q in questions:
        q.describe()
        test = globals().get(f"q{q.number}")
        print("Output:")
        if test:
            test(q)
        else:
            print("  (no test written for this question)")
        print()


# A copy of the quiz, used only when QUIZ_FILE cannot be found.
QUIZ_MARKDOWN = r'''# Weekly Quiz Pre-Reading 2: Decision Making

Opened: Wednesday, 23 September 2026, 8:00 PM  
Closes: Wednesday, 30 September 2026, 7:00 PM  

---

## [Quiz](https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928410)

1. If `download_time` stores the value 54.33, what is the result of the following condition  
`download_time < 60`

   - [x] (a) `True`
   - [ ] (b) Error
   - [ ] (c) `False`
   - [ ] (d) `None`

2. If `download_time` stores the value 60, what is the result of the following condition  
`download_time < 60`

   - [ ] (a) `True`
   - [ ] (b) `None`
   - [x] (c) `False`
   - [ ] (d) Error

3. The variables `amount_used` and `total_disk_space` store decimal values.  
Which of the following is the correct statement (in Python!) to check if the `amount_used` is greater than the `total_disk_space`?

   - [ ] (a) `if (amount_used > total_disk_space)`
   - [ ] (b) `if amount_used < total_disk_space:`
   - [x] (c) `if amount_used > total_disk_space:`
   - [ ] (d) `if (amount_used < total_disk_space)`

4. Which of the following is the correct statement (in Python!) to check if `percent_free` is equal to zero?

   - [ ] (a) `if (percent_free == 0)`
   - [ ] (b) `if (percent_free = 0)`
   - [ ] (c) `if percent_free = 0:`
   - [x] (d) `if percent_free == 0:`

5. A program is determining a message to display based on the percentage of free space. A code block starts with:  

   ```python
   if percent_free == 0:
      print("Warning: System full")
   ```

   Which of the following code blocks is the correct way (in Python!) to then check if `percent_free` is less than 5?

   - [ ] (a) `elif (percent_free < 5)`
   - [ ] (b) `else if percent_free < 5:`
   - [ ] (c) `else percent_free < 5:`
   - [ ] (d) `else if (percent_free < 5)`
   - [x] (e) `elif percent_free < 5:`

6. Which of the following code blocks is correct (in Python)?

   - [ ] (a)

     ```python
        elif:
            print("System has sufficient disk space")
     ```

   - [x] (b)

     ```python
        else:
            print("System has sufficient disk space")
     ```

   - [ ] (c)

     ```python
        else {
            print("System has sufficient disk space")
        }
     ```

   - [ ] (d)

     ```python
        else
            print("System has sufficient disk space")
     ```

7. What is the output of  
`print("Status:", "Yellow" if temperature > 27 else "Green")`  
when `temperature` is `18`?

   - [ ] (a) Yellow
   - [x] (b) Status: Green
   - [ ] (c) Green
   - [ ] (d) Status: Yellow

8. The variable `total` stores an integer (whole number). Which of the following if statements is the correct way to check if the total is equal to 7 or 11?

   - [ ] (a) `if total is 7 or 11:`
   - [x] (b) `if total == 7 or total == 11:`
   - [ ] (c) `if 7 == total == 11:`
   - [ ] (d) `if total == 7 or 11:`

9. Which of the following statements is the correct way to then check if the `total` is equal to 2, 3 or 12:

   - [ ] (a) `if total is 2, 3 or 12:`
   - [ ] (b) `if total == 2 == 3 == 12:`
   - [x] (c) `if total == 2 or total == 3 or total == 12:`
   - [ ] (d) `if total == 2 or 3 or 12:`

10. The variable `username` contains a string. What the is correct code to determine the length of the string, that is, the number of characters in the string contained in the `username` variable?

    - [x] (a) `len(username)`
    - [ ] (b) `username.length()`
    - [ ] (c) `username.len()`
    - [ ] (d) `length(username)`

11. A username must have between 4 and 8 characters (inclusive).  

    Which of the following is **_not_** the correct code for a condition to the check if the value of `username` contains a suitable number of characters?  

    Hint: If you find this a bit confusing, try it out in the interactive Python interpreter with different lengths of username, e.g. valid ones like "root", "joseph", "jbloggs" (3 of the answers should return **True**, and the incorrect answer should return **False**), and try invalid usernames such as "joe", "josephbloggs" and again check which answers correctly return **False**)  

    - [ ] (a) `not len(username) < 4 and not len(username) > 8`
    - [ ] (b) `4 <= len(username) <=8`
    - [x] (c) `len(username) >= 4 or len(username) <= 8`
    - [ ] (d) `len(username) >=4 and len(username) <= 8`

12. A username must have between 4 and 8 characters (inclusive).  
    Which of the following is the **_Pythonic_** code for a condition to the check if the value of `username` contains a suitable number of characters?
    - [x] (a) `4 <= len(username) <=8`
    - [ ] (b) `len(username) >= 4 or len(username) <= 8`
    - [ ] (c) `not len(username) < 4 and not len(username) > 8`
    - [ ] (d) `len(username) >=4 and len(username) <= 8`

13. The variable `username` contains a string. Assuming that the first character is a letter, which of the following is the correct condition to check if the first character of the string in `username` is a lowercase letter?

    - [ ] (a) `username[0].lower()`
    - [ ] (b) `username[1].lower()`
    - [ ] (c) `username[1].islower()`
    - [x] (d) `username[0].islower()`

14. The variable `username` contains a string. Which of the following is the correct code for a condition to check if all the characters in `username` are alphanumeric (i.e. letters and numbers)?

    - [x] (a) `username.isalnum()`
    - [ ] (b) `username.alnum()`
    - [ ] (c) `username.isalpha()`
    - [ ] (d) `username.alpha()`

15. A username is valid if
    - it has between 4 and 8 characters, inclusive  
    - and the first character is a lowercase letter  
    - and all the characters are alphanumeric  

    Which of the following combined conditions is the correct code to validate a username based on the above rules?

    - [ ] (a) `4 >= len(username) <= 8 or not username[0].islower() or not username.isalnum()`
    - [ ] (b) `4 >= len(username) <= 8 and not username[0].islower() and not username.isalnum()`
    - [ ] (c) `4 <= len(username) <= 8 or username[0].islower() or username.isalnum()`
    - [x] (d) `4 <= len(username) <= 8 and username[0].islower() and username.isalnum()`

16. What is the output from the following code?  

    ```python
    attendance = 0
    if attendance:
        print("Students attended class")
    else:
        print("No students attended class")
    ```

    - [ ] (a) Students attended class
    - [ ] (b) Empty string
    - [ ] (c) Syntax error
    - [x] (d) No students attended class

17. What is the output from the following code?

    ```python
    value = 10
    if value > 5:
        if value < 15:
            print("In range")
        else:
            print("Too high")
    else:
        print("Too low")
    ```

    - [ ] (a) Too high
    - [ ] (b) Too low
    - [x] (c) In range
    - [ ] (d) Nothing

18. Which of the following statements about the `match-case` structure is correct?

    - [ ] (a) The subject can only be a variable, and patterns cannot include multiple alternatives
    - [x] (b) The subject can be any expression, and patterns can include literals, variables, sequence patterns, or wildcards
    - [ ] (c) The subject must always be an integer, and patterns can only be integer literals
    - [ ] (d) The subject can be any expression, but patterns must always be simple constants

19. What is the output from the following code?

    ```python
    greeting = "hello"
    match greeting:
        case "hi":
            print("Hi")
        case "Hello":
            print("Hello")
        case "HELLO":
            print("HELLO")
        case _:
            print("Other")
    ```

    - [ ] (a) Hi
    - [ ] (b) Hello
    - [x] (c) Other
    - [ ] (d) HELLO

20. Assuming `connected` contains a boolean value, which of the following is the most Pythonic way to rewrite the following code?

    ```python
    if connected == False:
        print("Failed to connect")
    ```

    - [ ] (a)

      ```python
         if bool(connected) == False:
             print("Failed to connect")
      ```

    - [ ] (b)

      ```python
         if connected is False:
             print("Failed to connect")
      ```

    - [ ] (c)

      ```python
         if connected not True:
             print("Failed to connect")
      ```

    - [x] (d)

      ```python
         if not connected:
             print("Failed to connect")
      ```
'''

main()
