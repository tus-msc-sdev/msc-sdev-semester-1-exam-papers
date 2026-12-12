"""
Quiz 9 explained
Prints each question and its four options, runs every option as real Python,
and shows PASS or FAIL for it with the reason why.
"""

import re
import textwrap

LETTERS = "abcd"
WIDTH = 78
summary = {}


def short(result):
    """A short readable form of what a re function returned."""
    if isinstance(result, re.Match):
        return f"Match object, text '{result.group()}'"
    return repr(result)


def question(number, text, options, tests=""):
    """Print a question, test every option, and print PASS or FAIL for each."""
    print("=" * WIDTH)
    print(textwrap.fill(f"Q{number}. {text}", WIDTH, subsequent_indent="    "))
    if tests:
        print(textwrap.fill(tests, WIDTH, initial_indent="    Test: ",
                            subsequent_indent="          "))
    print("-" * WIDTH)
    correct = []
    for i, (code, why, run) in enumerate(options):
        ok, evidence = run()
        if ok:
            correct.append(LETTERS[i])
        verdict = "PASS - correct answer" if ok else "FAIL - wrong answer"
        print(f"  ({LETTERS[i]}) {code}")
        print(f"      {verdict}")
        print(textwrap.fill(f"Result: {evidence}", WIDTH, initial_indent="      ",
                            subsequent_indent="              "))
        print(textwrap.fill(f"Why: {why}", WIDTH, initial_indent="      ",
                            subsequent_indent="           "))
        print()
    summary[number] = correct
    print(f"  ANSWER: {' and '.join(correct)}\n")


def string_option(regex, string, want_match, why):
    """An option that is a string: does the regex match it, as the question wants?"""
    def run():
        matched = re.search(regex, string) is not None
        return matched == want_match, "the regex " + (
            "matches it" if matched else "does not match it")
    return string, why, run


def regex_option(regex, good, bad, why):
    """An option that is a regex: it must accept every good and reject every bad string."""
    def run():
        try:
            missed = [s for s in good if not re.search(regex, s)]
            wrongly = [s for s in bad if re.search(regex, s)]
        except re.error as error:
            return False, f"Python refuses it: not a valid regex ({error})"
        notes = []
        if missed:
            notes.append(f"wrongly rejects {missed}")
        if wrongly:
            notes.append(f"wrongly accepts {wrongly}")
        return not notes, "; ".join(notes) or "accepts every good string, rejects every bad one"
    return regex, why, run


def tests_text(good, bad):
    return f"must match {good}; must NOT match {bad}"


def function_option(code, call, check, why):
    """An option that is code: call() returns values, check(values) says if it is right."""
    def run():
        values = call()
        return check(values), " | ".join(f"{k} -> {short(v)}" for k, v in values.items())
    return code, why, run


# ---------------------------------------------------------------------------
# Q1 to Q4: which strings match a regex
# ---------------------------------------------------------------------------
DEBIAN = r"^[a-z][-a-z0-9_]*$"
JAVASCRIPT = r"^[a-zA-Z_$][a-zA-Z0-9_$]*$"

question(1, "The regex ^[a-z][-a-z0-9_]*$ represents valid usernames in Debian. "
         "Which of the following will match the regex?", [
    string_option(DEBIAN, "1_spartacus_here", True,
                  "It starts with the digit 1. The first character must be a letter a-z."),
    string_option(DEBIAN, "i_am_Sparatacus", True,
                  "It has a capital S. Only lower case a-z is allowed."),
    string_option(DEBIAN, "i'm_sparatacus", True,
                  "It has an apostrophe, which is not in the allowed set [-a-z0-9_]."),
    string_option(DEBIAN, "i_am_sparatacus", True,
                  "It starts with i, then only lower case letters and underscores."),
])

question(2, "The regex ^[a-z][-a-z0-9_]*$ represents valid usernames in Debian. "
         "Which of the following will NOT match the regex?", [
    string_option(DEBIAN, "i_am_groot.", False,
                  "The full stop is not in [-a-z0-9_], so the match fails. This is the one."),
    string_option(DEBIAN, "i", False,
                  "One letter does match: the first class takes it and * allows zero more."),
    string_option(DEBIAN, "i_am_3rd_groot", False,
                  "It does match: digits are allowed after the first character."),
    string_option(DEBIAN, "groot-1-am", False,
                  "It does match: a hyphen is allowed (it is the first item in the class)."),
])

question(3, "The regex ^[a-zA-Z_$][a-zA-Z0-9_$]*$ represents valid variable names in "
         "JavaScript. Which of the following will match the regex?", [
    string_option(JAVASCRIPT, "$is_this_valid", True,
                  "A $ is allowed as the first character, and the rest is valid."),
    string_option(JAVASCRIPT, "is_this_valid?", True,
                  "The ? is not allowed anywhere in the name."),
    string_option(JAVASCRIPT, "1_is_valid", True,
                  "It starts with a digit. The first character cannot be a digit."),
    string_option(JAVASCRIPT, "this-is-valid", True,
                  "A hyphen is not allowed in this regex."),
])

question(4, "The regex ^[a-zA-Z_$][a-zA-Z0-9_$]*$ represents valid variable names in "
         "JavaScript. Which of the following will NOT match the regex?", [
    string_option(JAVASCRIPT, "4ever", False,
                  "It starts with a digit, so it fails to match. This is the one."),
    string_option(JAVASCRIPT, "$", False,
                  "It does match: $ is a valid first character and * allows nothing more."),
    string_option(JAVASCRIPT, "$4ever", False,
                  "It does match: a digit is fine after the first character."),
    string_option(JAVASCRIPT, "$4ever$", False,
                  "It does match: $ is allowed anywhere."),
])

# ---------------------------------------------------------------------------
# Q5 to Q12: which regex is correct
# ---------------------------------------------------------------------------
good, bad = ["my_var1", "_", "A9"], ["", "a-b", "a b"]
question(5, "A variable name can only consist of letters, numbers and underscores. "
         "What is the correct regex? (2 correct answers)", [
    regex_option(r"^\w*$", good, bad,
                 "\\w is letter, digit or underscore, but * allows zero characters, so "
                 "the empty string passes. A name needs at least one character."),
    regex_option(r"^\w+$", good, bad,
                 "\\w is letter, digit or underscore and + needs one or more. Correct."),
    regex_option(r"^[a-zA-Z0-9_]+$", good, bad,
                 "The same set written out, with + for one or more. Correct."),
    regex_option(r"^[a-zA-Z0-9_]*$", good, bad,
                 "The right set, but * allows the empty string."),
], tests_text(good, bad))

good, bad = ["_name1", "Name", "a"], ["1name", "$name", "", "a-b"]
question(6, "A variable name in Python can only consist of letters, numbers and "
         "underscores and cannot start with a number. What is the correct regex?", [
    regex_option(r"^\w\w\*$", good, bad,
                 "The \\* is a literal asterisk, so it only matches two word characters "
                 "followed by a *."),
    regex_option(r"^[^0-9][a-zA-Z0-9_]*$", good, bad,
                 "[^0-9] means any character except a digit, so $ or - could start the name."),
    regex_option(r"^[0-9][a-zA-Z0-9_]*$", good, bad,
                 "It forces the first character to be a digit: the opposite of the rule."),
    regex_option(r"^[a-zA-Z_][a-zA-Z0-9_]*$", good, bad,
                 "The first character is a letter or underscore; the rest can also be digits."),
], tests_text(good, bad))

good, bad = ["6.25", "3.0"], [".", "6.", ".5", "6x25", "3"]
question(7, "Which is the correct regex for a decimal number, such as 6.25 or 3.0?", [
    regex_option(r"^\d+\.\d+$", good, bad,
                 "Digits, a literal full stop, digits. Both parts are required. Correct."),
    regex_option(r"^\d*\.\d*$", good, bad,
                 "* lets either side be empty, so a lone . passes."),
    regex_option(r"^\d+\.\d*$", good, bad,
                 "\\d* after the full stop lets it be empty, so 6. passes."),
    regex_option(r"^\d+.\d+$", good, bad,
                 "The unescaped . matches ANY character, so 6x25 passes."),
], tests_text(good, bad))

good, bad = ["6.25", "3"], ["3.", ".5", "1.2.3", ""]
question(8, "Which is the correct regex for a decimal number where no unnecessary "
         "zeros are shown to the right of the decimal point, e.g. 6.25 or 3?", [
    regex_option(r"^\d+(\.\d+)?$", good, bad,
                 "The ? makes the whole group (full stop plus digits) optional. Correct."),
    regex_option(r"^\d+(\.\d+)$", good, bad,
                 "The group has no ?, so it is compulsory and a plain 3 fails."),
    regex_option(r"^\d+\.\d+?$", good, bad,
                 "\\d+? is a lazy match, not an optional one. The full stop is still "
                 "compulsory, so 3 fails."),
    regex_option(r"^\d+(\.\d+)*$", good, bad,
                 "* allows the group to repeat, so 1.2.3 passes."),
], tests_text(good, bad))

good, bad = ["$123.45"], ["$123", "$.", "123.45"]
question(9, "Which is the correct regex for US Dollars in the form $xyz.dd?", [
    regex_option(r"^\$\d+\.\d+$", good, bad,
                 "\\$ is a literal dollar sign, then digits, a literal full stop, digits. "
                 "Correct."),
    regex_option(r"^$\d+.\d+$", good, bad,
                 "An unescaped $ means end of string, so nothing can follow it. The . "
                 "also matches any character."),
    regex_option(r"^$\d+\.\d+$", good, bad,
                 "The unescaped $ is again the end-of-string anchor, so it can never match."),
    regex_option(r"^\$\d*\.\d*$", good, bad,
                 "* allows empty digits, so $. passes."),
], tests_text(good, bad))

good, bad = ["$123.45", "$123"], ["$", "$.", "$123.", "123"]
question(10, "Which is the correct regex for US Dollars in the form $xyz.dd or $xyz?", [
    regex_option(r"^\$\d+(\.\d+)?$", good, bad,
                 "The pence part (full stop plus digits) is optional as a whole. Correct."),
    regex_option(r"^\$\d+\(.\d+)*$", good, bad,
                 "\\( is a literal bracket, so the later ) has no opening bracket. "
                 "It is not even a valid regex."),
    regex_option(r"^\$\d+(\.\d+)+$", good, bad,
                 "+ makes the pence compulsory, so $123 fails."),
    regex_option(r"^\$\d+\.(\d+)?$", good, bad,
                 "The full stop is compulsory, so $123 fails and $123. passes."),
], tests_text(good, bad))

good, bad = ["2021-22-19", "2022-01-08"], ["2022-1-8", "--", "1-2-3"]
question(11, "Which is the correct regex for an ISO date yyyy-mm-dd with zero-padding, "
         "2021-22-19 or 2022-01-08?", [
    regex_option(r"^\d*-\d*-\d*$", good, bad,
                 "* allows empty parts, so -- passes."),
    regex_option(r"^\d+-\d+-\d+$", good, bad,
                 "+ allows any number of digits, so 1-2-3 and 2022-1-8 pass."),
    regex_option(r"^\d{4}-\d{2}-\d{2}$", good, bad,
                 "Exactly four, two and two digits. Correct."),
    regex_option(r"^\d-\d-\d$", good, bad,
                 "Each part is exactly one digit, so a real date fails."),
], tests_text(good, bad))

good, bad = ["19/11/2021", "8/1/2022"], ["//2022", "8/1/2", "008/1/2022"]
question(12, "Which is the correct regex for dd/mm/yyyy without zero-padding, "
         "e.g. 19/11/2021 or 8/1/2022?", [
    regex_option(r"^\d{,2}/\d{,2}/\d{4}$", good, bad,
                 "In Python {,2} means zero to two digits, so //2022 passes."),
    regex_option(r"^\d{2}/\d{2}/\d{4}$", good, bad,
                 "{2} demands exactly two digits, so 8/1/2022 fails."),
    regex_option(r"^\d{1,2}/\d{1,2}/\d{4}$", good, bad,
                 "One or two digits for day and month, exactly four for the year. Correct."),
    regex_option(r"^\d{1,2}/\d{1,2}/\d{1,4}$", good, bad,
                 "{1,4} lets the year be 1 to 4 digits, so 8/1/2 passes."),
], tests_text(good, bad))

# ---------------------------------------------------------------------------
# Q13 to Q15: which re function
# ---------------------------------------------------------------------------
USERNAME = "[a-z][-a-z0-9_]*"


def validate(function):
    return {"'i_am_ok'": function(USERNAME, "i_am_ok"), "'ab!'": function(USERNAME, "ab!")}


def is_validator(values):
    return bool(values["'i_am_ok'"]) and not values["'ab!'"]


question(13, "A Python program needs to validate user input to check if it is a valid "
         "username using the regex ^[a-z][-a-z0-9_]*$. Which is the correct code?", [
    function_option('re.match("[a-z][-a-z0-9_]*", username)',
                    lambda: validate(re.match), is_validator,
                    "match only anchors at the START, so 'ab!' matches the 'ab' part."),
    function_option('re.search("[a-z][-a-z0-9_]*", username)',
                    lambda: validate(re.search), is_validator,
                    "search finds a match ANYWHERE, so 'ab!' still matches 'ab'."),
    function_option('re.findall("[a-z][-a-z0-9_]*", username)',
                    lambda: validate(re.findall), is_validator,
                    "findall returns a list, here ['ab'], which counts as true. It does "
                    "not check the whole string."),
    function_option('re.fullmatch("[a-z][-a-z0-9_]*", username)',
                    lambda: validate(re.fullmatch), is_validator,
                    "fullmatch needs the WHOLE string to match, which is what validation "
                    "means. 'ab!' gives None. Correct."),
], "a valid name must give a true result, 'ab!' must give a false one")

contents = "alice bob-2 _x carol"
expected = ["alice", "bob-2", "x", "carol"]
question(14, "A Python program has read in the contents of a file and needs to extract "
         "ALL valid usernames from it. Which is the correct code?", [
    function_option('re.match("[a-z][-a-z0-9_]*", contents)',
                    lambda: {"result": re.match(USERNAME, contents)},
                    lambda v: v["result"] == expected,
                    "match returns one Match object for the start only, not all of them."),
    function_option('re.search("[a-z][-a-z0-9_]*", contents)',
                    lambda: {"result": re.search(USERNAME, contents)},
                    lambda v: v["result"] == expected,
                    "search returns only the FIRST match."),
    function_option('re.findall("[a-z][-a-z0-9_]*", contents)',
                    lambda: {"result": re.findall(USERNAME, contents)},
                    lambda v: v["result"] == expected,
                    "findall returns a list of every match. Correct."),
    function_option('re.fullmatch("[a-z][-a-z0-9_]*", contents)',
                    lambda: {"result": re.fullmatch(USERNAME, contents)},
                    lambda v: v["result"] == expected,
                    "fullmatch needs the whole contents to be one username, so it gives None."),
], f"contents = '{contents}'; the answer must be {expected}")


def text_of(result):
    return result.group() if isinstance(result, re.Match) else result


regex = re.compile(USERNAME)
line = "12345 alice bob"
question(15, "The regex was compiled with regex = re.compile('[a-z][-a-z0-9_]*'). The "
         "program processes each line and needs the FIRST valid username on the line. "
         "Which is the correct code?", [
    function_option("re.fullmatch(regex, line)",
                    lambda: {"result": re.fullmatch(regex, line)},
                    lambda v: text_of(v["result"]) == "alice",
                    "fullmatch needs the whole line to be a username, so it gives None."),
    function_option("re.match(regex, line)",
                    lambda: {"result": re.match(regex, line)},
                    lambda v: text_of(v["result"]) == "alice",
                    "match only looks at the start of the line, which is a digit, so None."),
    function_option("re.search(regex, line)",
                    lambda: {"result": re.search(regex, line)},
                    lambda v: text_of(v["result"]) == "alice",
                    "search scans along the line and returns the first match. Correct."),
    function_option("re.findall(regex, line)",
                    lambda: {"result": re.findall(regex, line)},
                    lambda v: text_of(v["result"]) == "alice",
                    "findall returns a list of ALL the usernames, not just the first."),
], f"line = '{line}'; the answer must be 'alice'")

# ---------------------------------------------------------------------------
# Q16 to Q20: capture groups on a web server log line
# ---------------------------------------------------------------------------
log_line = ('83.149.9.216 - - [17/Apr/2015:10:05:03 +0000] "GET /presentations/'
            'logstash-monitorama-2013/images/kibana-search.png HTTP/1.1"')
regex = re.compile(r"((?:\d{1,3}\.){3}\d{1,3}) - - \[(\d{1,2}/[A-Z][a-z]{2}/\d{4})")
match = re.search(regex, log_line)
WHOLE = "83.149.9.216 - - [17/Apr/2015"
LOG_TESTS = ("match = re.search(regex, line) gives group(0) = '" + WHOLE +
             "', group(1) = '83.149.9.216', group(2) = '17/Apr/2015'")


def group_option(argument, expected, why):
    """An option such as match.group(1): is its value the one the question wants?"""
    def call():
        return {f"match.group({argument})": match.group(*([int(argument)] if argument else []))}
    code = f"match.group({argument})"
    return function_option(code, call, lambda v: list(v.values())[0] == expected, why)


question(16, "A regex captures the IP address and the date of a web server log line "
         "separately. Which displays the MATCHED STRING? (2 correct answers)", [
    group_option("2", WHOLE, "group(2) is only the second capture: the date."),
    group_option("0", WHOLE, "group(0) is always the whole matched string. Correct."),
    group_option("1", WHOLE, "group(1) is only the first capture: the IP address."),
    group_option("", WHOLE, "group() with no number means group(0), the whole match. Correct."),
], LOG_TESTS)

question(17, "Which displays the captured IP ADDRESS?", [
    group_option("1", "83.149.9.216",
                 "group(1) is the first pair of round brackets: the IP address. Correct."),
    group_option("", "83.149.9.216", "group() is the whole match, not just the IP address."),
    group_option("2", "83.149.9.216", "group(2) is the second pair of brackets: the date."),
    group_option("0", "83.149.9.216", "group(0) is the whole match, not just the IP address."),
], LOG_TESTS)

question(18, "Which displays the captured DATE?", [
    group_option("2", "17/Apr/2015",
                 "group(2) is the second capture. The inner (?:...) is non-capturing, so "
                 "it is not counted. Correct."),
    group_option("0", "17/Apr/2015", "group(0) is the whole match, not just the date."),
    group_option("1", "17/Apr/2015", "group(1) is the IP address."),
    group_option("", "17/Apr/2015", "group() is the whole match, not just the date."),
], LOG_TESTS)

try:
    outcome = f"'{match.group(3)}'"
except IndexError as error:
    outcome = f"IndexError ({error})"


def outcome_option(code, expected, why):
    return code, why, lambda: (outcome.startswith(expected),
                               f"print(match.group(3)) actually gives {outcome}")


question(19, "Assuming the line contains a match, what is the result of "
         "print(match.group(3))?", [
    outcome_option("Empty string", "''",
                   "Python does not give an empty string for a group that does not exist."),
    outcome_option("None", "None",
                   "None is only given for a group that exists but did not take part in "
                   "the match. Group 3 does not exist at all."),
    outcome_option("The value of line", "'83",
                   "Only group(0) gives matched text. It is never the whole line."),
    outcome_option("IndexError", "IndexError",
                   "There are only 2 capturing groups, so asking for group 3 raises "
                   "IndexError. Correct."),
], LOG_TESTS)

no_match = re.search(regex, "no address here")
question(20, "If the line does NOT contain a match, what is the result of "
         "match = re.search(regex, line)?", [
    ("match contains the value of line",
     "search returns a Match object or None. It never returns the line itself.",
     lambda: (no_match == "no address here", f"match is {short(no_match)}")),
    ("match is an empty string",
     "search never returns a string, empty or otherwise.",
     lambda: (no_match == "", f"match is {short(no_match)}")),
    ("match is None",
     "When nothing matches, search returns None. That is why programs test "
     "'if match:' before using it. Correct.",
     lambda: (no_match is None, f"match is {short(no_match)}")),
    ("an exception is generated",
     "No exception is raised: search quietly returns None.",
     lambda: (False, f"no exception was raised; match is {short(no_match)}")),
], "the line 'no address here' has no IP address")

# ---------------------------------------------------------------------------
# summary
# ---------------------------------------------------------------------------
print("=" * WIDTH)
print("SUMMARY OF ANSWERS")
print("-" * WIDTH)
for number, letters in summary.items():
    print(f"  Q{number:<2} {' and '.join(letters)}")
