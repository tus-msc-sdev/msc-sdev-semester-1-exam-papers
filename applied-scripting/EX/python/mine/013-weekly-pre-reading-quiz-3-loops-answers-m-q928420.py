"""
Quiz test program: Weekly Pre-Reading Quiz 3 (Loops).

Reads the quiz markdown file (QUIZ_FILE), prints each question with its
options, then runs the code from the question and from its options and prints
the results, so the ticked [x] answer can be checked against real output.

No input is asked for. Every value a test needs comes from the question text,
or is a sample value written next to that test.

If QUIZ_FILE is not next to this script (for example in an online compiler),
the copy of the quiz at the bottom of this file is used instead.

Everything printed also goes to OUTPUT_FILE while SAVE_TO_FILE is True. Set it
to False to print to the screen only. The output is written to the file as it
is printed. It is not collected into a string first.

Loops are never left to run forever. A loop that does not end is stopped after
50 times and reported as a RuntimeError.
"""

import contextlib
import io
import re
import string
import sys
import textwrap

QUIZ_FILE = "quiz3_solution.md"

SAVE_TO_FILE = True  # True: also save everything printed to OUTPUT_FILE
OUTPUT_FILE = "013-weekly-pre-reading-quiz-3-loops-answers-m-q928420.txt"

QUESTION_LINE = re.compile(r"^(\d+)\. (.*)$")
OPTION_LINE = re.compile(r"^\s*- \[([ x])\] \(([a-z])\)\s*(.*)$")
INLINE_CODE = re.compile(r"`([^`]+)`[:.;]?")
ITALIC = re.compile(r"(?<!\w)_(?=\S)(.+?)(?<=\S)_(?!\w)")

# Templates. The code of each option is dropped in where {option} is.
OPTION = "{option}"
IF_ELSE = "{option}\n    print(True)\nelse:\n    print(False)"
# For options that are all while loops. True means the loop goes round at least
# once, False means it never starts. The break stops it going round forever.
WHILE_ONCE = "{option}\n    print(True)\n    break\nelse:\n    print(False)"
# For options that mix while and if. The body adds 1 to total each time round.
LOOP_ON_TOTAL = (
    "runs = 0\n"
    "{option}\n"
    "    runs += 1\n"
    "    total += 1\n"
    "    if runs > 50:\n"
    "        raise RuntimeError('loop never ends')\n"
    "print(total)"
)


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
    text = text.replace("\\_", "_")
    text = ITALIC.sub(r"\1", text)
    return re.sub(r" {2,}", " ", text)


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
    # The quiz has non-breaking spaces in places. Python rejects them in code.
    markdown = markdown.replace("\xa0", " ")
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


def test_stem(q, runner, template=OPTION, **variables):
    """Run the code that is written in the question itself."""
    if q.stem_code is None:
        print("  (no code in this question)")
        return
    show("code:", q.stem_code, runner(fill(template, q.stem_code), **variables))


def test_options(options, runner, template=OPTION, **variables):
    """Run every option with the same variables. One result per option."""
    for key, code in options.items():
        show(f"({key})", code, runner(fill(template, code), **variables))


def test_table(options, runner, cases, template=OPTION, expected=None, **common):
    """Run every option for every case. One row per case, one column per option.

    cases is a list of dicts of variables. common holds variables that are the
    same for every case. expected, if given, is a function of the case
    variables that says what the right result is.
    """
    header = ["case"] + (["expected"] if expected else []) + list(options)
    rows = [header]
    for case in cases:
        row = [", ".join(f"{name}={value!r}" for name, value in case.items())]
        if expected:
            row.append(repr(expected(**case)))
        for code in options.values():
            row.append(short(runner(fill(template, code), **common, **case)))
        rows.append(row)
    widths = [max(len(row[i]) for row in rows) for i in range(len(header))]
    for row in rows:
        print("  " + "  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())


# ---------------------------------------------------------------------------
# The 20 questions. Each one says which runner to use and what values to pass.
# ---------------------------------------------------------------------------

# The user "aladdin" and the password "open_sesame" are in the question.
LOGINS = [
    {"username": "aladdin", "password": "open_sesame"},
    {"username": "aladdin", "password": "wrong"},
    {"username": "wrong", "password": "open_sesame"},
    {"username": "wrong", "password": "wrong"},
]
CHARACTERS = ("a", "Z", "7", "_", "-", " ", "@")


def both_correct(username, password):
    return username == "aladdin" and password == "open_sesame"


def valid_character(character):
    return character in string.ascii_letters + string.digits + "_"


def q1(q):
    test_table(q.codes, run_code, LOGINS, IF_ELSE, expected=both_correct)


def q2(q):
    test_table(q.codes, run_code, LOGINS, IF_ELSE, expected=lambda **login: not both_correct(**login))


def q3(q):
    # True means the loop goes round again. It should, unless both are correct.
    test_table(q.codes, run_code, LOGINS, WHILE_ONCE, expected=lambda **login: not both_correct(**login))


def q4(q):
    # count starts at zero. The body adds 1 to it and counts how often it ran.
    template = (
        "count = 0\n"
        "runs = 0\n"
        "{option}\n"
        "    runs += 1\n"
        "    count += 1\n"
        "print('body ran', runs, 'times')"
    )
    test_options(q.codes, run_code, template)


def q5(q):
    demo = """
        for i in range(5):
            if i == 2:
                break
            print("loop", i)
        print("after the loop")
    """
    test_options({"break": textwrap.dedent(demo).strip()}, run_code)


def q6(q):
    demos = {
        "finishes": """
            count = 0
            while count < 3:
                count += 1
                print("loop", count)
            else:
                print("else ran")
        """,
        "break": """
            count = 0
            while count < 3:
                count += 1
                print("loop", count)
                if count == 2:
                    break
            else:
                print("else ran")
            print("done")
        """,
    }
    test_options({key: textwrap.dedent(code).strip() for key, code in demos.items()}, run_code)


def q7(q):
    cases = [{"play_again": True}, {"play_again": False}]
    test_table(q.codes, run_code, cases, WHILE_ONCE, expected=lambda play_again: play_again)


def q8(q):
    test_options(q.codes, run_code, WHILE_ONCE)


def q9(q):
    # total ends up as the final value of total. It should stop at point.
    cases = [{"total": 3, "point": 7}, {"total": 3, "point": 5}]
    test_table(q.codes, run_code, cases, LOOP_ON_TOTAL, expected=lambda total, point: point)


def q10(q):
    # It should stop at point, or at 7 if total reaches 7 first.
    cases = [{"total": 3, "point": 5}, {"total": 3, "point": 9}]
    test_table(q.codes, run_code, cases, LOOP_ON_TOTAL, expected=lambda total, point: min(point, 7))


def q11(q):
    template = "runs = 0\n{option}\n    runs += 1\nprint('body ran', runs, 'times')"
    test_options(q.codes, run_code, template)


def q12(q):
    # The question has its code on one line, which is still valid Python.
    test_stem(q, run_code, "{option}\nprint('i afterwards =', i)")


def q13(q):
    # The question has its code on one line, which is not valid here, so it
    # is written out in full.
    code = 'for i in range(10):\n    print(i)\nelse:\n    print("Finished")'
    show("code:", code, run_code(code))


def q14(q):
    template = "letters = []\n{option}\n    letters.append(character)\nprint(letters)"
    test_options(q.codes, run_code, template, variable_name="cat")


def q15(q):
    cases = [{"character": c} for c in CHARACTERS]
    test_table(q.codes, run_code, cases, IF_ELSE, expected=valid_character)


def q16(q):
    cases = [{"character": c} for c in CHARACTERS]
    test_table(q.codes, run_code, cases, IF_ELSE, expected=lambda character: not valid_character(character))


def q17(q):
    # In the quiz the colon is outside the backticks, so the template adds it.
    cases = [{"character": c} for c in ("a", "A", "5", "_")]
    template = "{option}:\n    print(True)\nelse:\n    print(False)"
    test_table(q.codes, run_code, cases, template, expected=lambda character: character in string.ascii_lowercase)


def q18(q):
    test_options(q.codes, run_code, "{option}\nprint(ascii_lowercase)")


def q19(q):
    # Position of the letter in the alphabet: a is 0, d is 3, z is 25.
    cases = [{"character": c} for c in ("a", "d", "z")]
    test_table(
        q.codes, run_code, cases, "{option}\nprint(index)",
        expected=lambda character: ord(character) - ord("a"),
        ascii_lowercase=string.ascii_lowercase,
    )


def q20(q):
    cases = [{"index": i} for i in (0, 1, 2, 12, 25)]
    test_table(
        q.codes, run_expr, cases,
        expected=lambda index: string.ascii_lowercase[::-1][index],
        ascii_lowercase=string.ascii_lowercase,
    )


# ---------------------------------------------------------------------------

class Tee:
    """Send everything written to it to several places at once, as it happens."""

    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for stream in self.streams:
            stream.write(text)
        return len(text)

    def flush(self):
        for stream in self.streams:
            stream.flush()

    def __getattr__(self, name):  # anything else, such as .encoding, asks the screen
        return getattr(self.streams[0], name)


def run_quiz():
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


def main():
    if not SAVE_TO_FILE:
        run_quiz()
        return
    try:
        file = open(OUTPUT_FILE, "w", encoding="utf-8")
    except OSError as error:
        print(f"(output not saved, could not write {OUTPUT_FILE}: {error})")
        run_quiz()
        return
    print(f"(output also saved to {OUTPUT_FILE})")
    # print() itself is unchanged. Only where sys.stdout points is swapped for
    # the length of the run. run_code does the same on its own, for the code it
    # tests, and puts it back to this when it is done.
    with file, contextlib.redirect_stdout(Tee(sys.stdout, file)):
        run_quiz()


# A copy of the quiz, used only when QUIZ_FILE cannot be found.
QUIZ_MARKDOWN = r'''# Weekly Pre-Reading Quiz 3: Loops

## Completion requirements

Opened: Wednesday, 30 September 2026, 8:00 PM  
Closes: Wednesday, 7 October 2026, 7:00 PM  

---

*This quiz will contribute to your Continuous Assessment marks for this Module.*

Answer the following questions on your own, in your own time, before the deadline.

The quiz works in Adaptive Mode, which means that can repeatedly attempt each question until you get it correct, you lose one third of the marks for each incorrect answer.

You are encouraged to use the Interactive Python Interpreter if you need it to help you answer the questions. 

---

## [Quiz](https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928410)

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
'''

main()
