"""
Weekly Pre-Reading Quiz 9 - Regular Expressions
Runnable demonstrations for all 20 quiz answers.

Run:
    python quiz9_regex_proofs.py

Each question prints PASS when the Python behaviour agrees with the answer
marked in 15-weekly-pre-reading-quiz-9-regular-expressions-solution.md.
Only the standard library re module is used.
"""

import re


def check(number, description, condition):
    if not condition:
        raise AssertionError(f"Question {number} failed: {description}")
    print(f"Q{number:02}: PASS - {description}")


def matches(regex, text):
    """True if the whole text matches the regex (the regexes below are anchored)."""
    return re.search(regex, text) is not None


# ---------------------------------------------------------------------------
# Q1 - Q2: Debian usernames ^[a-z][-a-z0-9_]*$
# ---------------------------------------------------------------------------
DEBIAN = r"^[a-z][-a-z0-9_]*$"

# Q1 - only (d) matches. (a) starts with a digit, (b) has a capital letter,
# (c) has an apostrophe.
check(1, "only (d) i_am_sparatacus matches the Debian username regex",
      [matches(DEBIAN, s) for s in
       ("1_spartacus_here", "i_am_Sparatacus", "i'm_sparatacus", "i_am_sparatacus")]
      == [False, False, False, True])

# Q2 - (a) i_am_groot. does NOT match: a full stop is not allowed.
check(2, "(a) i_am_groot. does not match; the other three do",
      [matches(DEBIAN, s) for s in
       ("i_am_groot.", "i", "i_am_3rd_groot", "groot-1-am")]
      == [False, True, True, True])

# ---------------------------------------------------------------------------
# Q3 - Q4: JavaScript variable names ^[a-zA-Z_$][a-zA-Z0-9_$]*$
# ---------------------------------------------------------------------------
JAVASCRIPT = r"^[a-zA-Z_$][a-zA-Z0-9_$]*$"

# Q3 - only (a) $is_this_valid matches ($ is allowed as the first character).
check(3, "only (a) $is_this_valid matches the JavaScript variable regex",
      [matches(JAVASCRIPT, s) for s in
       ("$is_this_valid", "is_this_valid?", "1_is_valid", "this-is-valid")]
      == [True, False, False, False])

# Q4 - (a) 4ever is the one that does not match (starts with a digit).
check(4, "(a) 4ever does not match; $, $4ever and $4ever$ do",
      [matches(JAVASCRIPT, s) for s in ("4ever", "$", "$4ever", "$4ever$")]
      == [False, True, True, True])

# ---------------------------------------------------------------------------
# Q5 - Q6: letters, numbers and underscores
# ---------------------------------------------------------------------------
# Q5 - a name needs at least one character, so + is right: (b) and (c).
# (a) and (d) use * and so also accept the empty string.
check(5, "(b) ^\\w+$ and (c) ^[a-zA-Z0-9_]+$ need one or more characters; (a) and (d) accept ''",
      matches(r"^\w+$", "my_var1") and matches(r"^[a-zA-Z0-9_]+$", "my_var1")
      and not matches(r"^\w+$", "") and not matches(r"^[a-zA-Z0-9_]+$", "")
      and matches(r"^\w*$", "") and matches(r"^[a-zA-Z0-9_]*$", ""))

# Q6 - (d) the first character must be a letter or underscore.
# (b) [^0-9] would also allow characters such as $ or - at the start.
check(6, "(d) ^[a-zA-Z_][a-zA-Z0-9_]*$ is correct; (b) wrongly allows '$name'",
      matches(r"^[a-zA-Z_][a-zA-Z0-9_]*$", "_name1")
      and not matches(r"^[a-zA-Z_][a-zA-Z0-9_]*$", "1name")
      and not matches(r"^[a-zA-Z_][a-zA-Z0-9_]*$", "$name")
      and matches(r"^[^0-9][a-zA-Z0-9_]*$", "$name")
      and not matches(r"^[0-9][a-zA-Z0-9_]*$", "name"))

# ---------------------------------------------------------------------------
# Q7 - Q8: decimal numbers
# ---------------------------------------------------------------------------
# Q7 - (a) needs digits on both sides of the decimal point.
check(7, "(a) ^\\d+\\.\\d+$ matches 6.25 and 3.0 but not '.' or '6.'",
      all(matches(r"^\d+\.\d+$", s) for s in ("6.25", "3.0"))
      and not matches(r"^\d+\.\d+$", ".") and not matches(r"^\d+\.\d+$", "6.")
      and matches(r"^\d*\.\d*$", ".")       # (b) accepts a lone full stop
      and matches(r"^\d+\.\d*$", "6.")      # (c) accepts 6.
      and matches(r"^\d+.\d+$", "6x25"))    # (d) the unescaped . matches any character

# Q8 - (a) the decimal part is optional as a whole: (\.\d+)?
check(8, "(a) ^\\d+(\\.\\d+)?$ matches 6.25 and 3 but not 3. or .5",
      all(matches(r"^\d+(\.\d+)?$", s) for s in ("6.25", "3"))
      and not matches(r"^\d+(\.\d+)?$", "3.")
      and not matches(r"^\d+(\.\d+)?$", ".5")
      and not matches(r"^\d+(\.\d+)$", "3")          # (b) decimal part is compulsory
      and not matches(r"^\d+\.\d+?$", "3")           # (c) the full stop is compulsory
      and matches(r"^\d+(\.\d+)*$", "1.2.3"))        # (d) allows 1.2.3

# ---------------------------------------------------------------------------
# Q9 - Q10: US Dollars
# ---------------------------------------------------------------------------
# Q9 - (a) the $ must be escaped and digits are needed either side of the point.
check(9, "(a) ^\\$\\d+\\.\\d+$ matches $123.45 but not $123 or $.",
      matches(r"^\$\d+\.\d+$", "$123.45")
      and not matches(r"^\$\d+\.\d+$", "$123")
      and not matches(r"^\$\d+\.\d+$", "$.")
      and matches(r"^\$\d*\.\d*$", "$.")             # (d) accepts $.
      and not matches(r"^$\d+\.\d+$", "$123.45"))    # (b)/(c) $ is an end-of-string anchor

# Q10 - (a) the pence are optional as a whole.
check(10, "(a) ^\\$\\d+(\\.\\d+)?$ matches $123.45 and $123",
      all(matches(r"^\$\d+(\.\d+)?$", s) for s in ("$123.45", "$123"))
      and not matches(r"^\$\d+(\.\d+)+$", "$123")   # (c) pence compulsory
      and not matches(r"^\$\d+\.(\d+)?$", "$123"))   # (d) full stop compulsory

# ---------------------------------------------------------------------------
# Q11 - Q12: dates
# ---------------------------------------------------------------------------
# Q11 - (c) exactly four, two and two digits.
check(11, "(c) ^\\d{4}-\\d{2}-\\d{2}$ matches 2022-01-08 only with zero padding",
      matches(r"^\d{4}-\d{2}-\d{2}$", "2022-01-08")
      and not matches(r"^\d{4}-\d{2}-\d{2}$", "2022-1-8")
      and matches(r"^\d*-\d*-\d*$", "--")            # (a) accepts '--'
      and matches(r"^\d+-\d+-\d+$", "1-2-3")         # (b) accepts 1-2-3
      and not matches(r"^\d-\d-\d$", "2022-01-08"))  # (d) single digits only

# Q12 - (c) one or two digits for the day and month, four for the year.
check(12, "(c) ^\\d{1,2}/\\d{1,2}/\\d{4}$ matches 19/11/2021 and 8/1/2022",
      all(matches(r"^\d{1,2}/\d{1,2}/\d{4}$", s) for s in ("19/11/2021", "8/1/2022"))
      and not matches(r"^\d{2}/\d{2}/\d{4}$", "8/1/2022")   # (b) needs padding
      and matches(r"^\d{,2}/\d{,2}/\d{4}$", "//2022")       # (a) {,2} allows nothing
      and matches(r"^\d{1,2}/\d{1,2}/\d{1,4}$", "8/1/2"))   # (d) a one-digit year

# ---------------------------------------------------------------------------
# Q13 - Q15: which re function to use
# ---------------------------------------------------------------------------
USERNAME = "[a-z][-a-z0-9_]*"      # note: no ^ and $ in the question's regex

# Q13 - validation needs the whole string to match: re.fullmatch.
check(13, "(d) re.fullmatch validates the whole string; the others accept 'ab!'",
      re.fullmatch(USERNAME, "i_am_ok") is not None
      and re.fullmatch(USERNAME, "ab!") is None
      and re.match(USERNAME, "ab!") is not None      # (a) only needs the start
      and re.search(USERNAME, "ab!") is not None     # (b) only needs a part
      and re.findall(USERNAME, "ab!") == ["ab"])     # (c) gives a list, never False

# Q14 - extracting every username from file contents: re.findall.
check(14, "(c) re.findall returns all the usernames in the contents",
      re.findall(USERNAME, "alice bob-2 _x carol") == ["alice", "bob-2", "x", "carol"]
      and re.search(USERNAME, "alice bob-2").group() == "alice"   # (b) only the first
      and re.match(USERNAME, "alice bob-2").group() == "alice")   # (a) only the first

# Q15 - the first username on a line, with a compiled regex: re.search(regex, line).
regex15 = re.compile(USERNAME)
line15 = "12345 alice bob"
check(15, "(c) re.search(regex, line) finds the first username anywhere in the line",
      re.search(regex15, line15).group() == "alice"
      and re.match(regex15, line15) is None          # (b) must start at the beginning
      and re.fullmatch(regex15, line15) is None      # (a) must be the whole line
      and re.findall(regex15, line15) == ["alice", "bob"])  # (d) every one, not the first

# ---------------------------------------------------------------------------
# Q16 - Q20: capture groups on a web server log line
# ---------------------------------------------------------------------------
line = ('83.149.9.216 - - [17/Apr/2015:10:05:03 +0000] "GET /presentations/'
        'logstash-monitorama-2013/images/kibana-search.png HTTP/1.1"')
regex = re.compile(r"((?:\d{1,3}\.){3}\d{1,3}) - - \[(\d{1,2}/[A-Z][a-z]{2}/\d{4})")
match = re.search(regex, line)
matched_text = "83.149.9.216 - - [17/Apr/2015"

# Q16 - the whole matched string is group(0), which group() also returns.
check(16, "(b) match.group(0) and (d) match.group() both give the whole matched string",
      match.group(0) == matched_text and match.group() == matched_text
      and match.group(1) != matched_text and match.group(2) != matched_text)

# Q17 - the first pair of round brackets captures the IP address.
check(17, "(a) match.group(1) is the captured IP address",
      match.group(1) == "83.149.9.216")

# Q18 - the second pair captures the date. (?:...) does not count as a group.
check(18, "(a) match.group(2) is the captured date",
      match.group(2) == "17/Apr/2015")

# Q19 - there are only two capturing groups, so group(3) raises IndexError.
try:
    match.group(3)
    raised = False
except IndexError:
    raised = True
check(19, "(d) match.group(3) raises IndexError: there are only 2 capturing groups",
      raised)

# Q20 - re.search returns None when nothing matches; it does not raise.
check(20, "(c) re.search returns None when the line does not match",
      re.search(regex, "no address here") is None)

print("\nAll 20 checks passed.")
