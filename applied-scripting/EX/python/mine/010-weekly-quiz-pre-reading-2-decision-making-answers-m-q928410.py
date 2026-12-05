"""
Weekly Pre-Reading Quiz 1: Python Basics - test code for all 20 questions.

How to use:
  - Run the file and type a question number (1-20) to run just that test,
    or press return to run all 20 in order.
  - Every test asks for its input. Press return to accept the default shown
    in the prompt, e.g. "(blank = 54.33)".
  - Needs Python 3.10 or newer (questions 18 and 19 use match-case).
"""

# If an online compiler gives the program no input at all, treat that the same
# as pressing return, so the defaults are used instead of crashing.
_real_input = input


def input(prompt=""):
    try:
        return _real_input(prompt)
    except EOFError:
        print()
        return ""


def q1():
    download_time = 54.33
    print(download_time < 60)


def q2():
    download_time = 60.0

    print(download_time < 60)


def q3():
    amount_used = 75.5
    total_disk_space = 50.0

    options = {
        "a": "if (amount_used > total_disk_space)",
        "b": "if amount_used < total_disk_space:",
        "c": "if amount_used > total_disk_space:",
        "d": "if (amount_used < total_disk_space)",
    }

    def run(stmt, **variables):
        code = stmt + "\n    result = True\nelse:\n    result = False\n"
        ns = dict(variables)
        try:
            exec(code, ns)
        except SyntaxError as e:
            return f"SyntaxError: {e.msg}"
        return ns["result"]

    for key, stmt in options.items():
        result = run(
            stmt,
            amount_used=amount_used,
            total_disk_space=total_disk_space,
        )
        if result is True:
            print(stmt)


def q4():
    percent_free = 0.0

    options = {
        "a": "if (percent_free == 0)",
        "b": "if (percent_free = 0)",
        "c": "if percent_free = 0:",
        "d": "if percent_free == 0:",
    }

    def run(stmt, **variables):
        code = stmt + "\n    result = True\nelse:\n    result = False\n"
        ns = dict(variables)
        try:
            exec(code, ns)
        except SyntaxError as e:
            return f"SyntaxError: {e.msg}"
        return ns["result"]

    for key, stmt in options.items():
        print(key, stmt, "->", run(stmt, percent_free=percent_free))


def q5():
    raw = input("Enter percent_free (blank = 3): ")
    percent_free = float(raw) if raw else 3.0

    options = {
        "a": "elif (percent_free < 5)",
        "b": "else if percent_free < 5:",
        "c": "else percent_free < 5:",
        "d": "else if (percent_free < 5)",
        "e": "elif percent_free < 5:",
    }

    for key, line in options.items():
        code = (
            "if percent_free == 0:\n"
            "    print('Warning: System full')\n"
            f"{line}\n"
            "    print('  less than 5 branch ran')\n"
        )
        print(f"--- {key}: {line}")
        try:
            exec(code, {"percent_free": percent_free})
            print("  valid syntax")
        except SyntaxError as e:
            print("  SyntaxError:", e.msg)


def q6():
    raw = input("Enter percent_free (blank = 50): ")
    percent_free = float(raw) if raw else 50.0

    preamble = (
        "if percent_free == 0:\n"
        "    print('Warning: System full')\n"
        "elif percent_free < 5:\n"
        "    print('Low space')\n"
    )

    options = {
        "a": "elif:\n    print('System has sufficient disk space')\n",
        "b": "else:\n    print('System has sufficient disk space')\n",
        "c": "else {\n    print('System has sufficient disk space')\n}\n",
        "d": "else\n    print('System has sufficient disk space')\n",
    }

    for key, block in options.items():
        print(f"--- {key}")
        try:
            exec(preamble + block, {"percent_free": percent_free})
            print("  valid syntax")
        except SyntaxError as e:
            print("  SyntaxError:", e.msg)


def q7():
    raw = input("Enter temperature (blank = 18): ")
    temperature = int(raw) if raw else 18

    print("Status:", "Yellow" if temperature > 27 else "Green")


def q8():
    import warnings
    warnings.filterwarnings("ignore")   # hides the SyntaxWarning that "is 7" produces

    raw = input("Enter total (blank = 7): ")
    total = int(raw) if raw else 7

    options = {
        "a": "if total is 7 or 11:",
        "b": "if total == 7 or total == 11:",
        "c": "if 7 == total == 11:",
        "d": "if total == 7 or 11:",
    }

    def run(stmt, total):
        code = stmt + "\n    result = True\nelse:\n    result = False\n"
        ns = {"total": total}
        try:
            exec(code, ns)
        except SyntaxError as e:
            return f"SyntaxError: {e.msg}"
        return ns["result"]

    print(f"total = {total}")
    for key, stmt in options.items():
        print(key, stmt, "->", run(stmt, total))

    print("\nSweep: which options accept each total?")
    for t in range(2, 13):
        print(t, {k: run(s, t) for k, s in options.items()})


def q9():
    import warnings
    warnings.filterwarnings("ignore")

    raw = input("Enter total (blank = 3): ")
    total = int(raw) if raw else 3

    options = {
        "a": "if total is 2, 3 or 12:",
        "b": "if total == 2 == 3 == 12:",
        "c": "if total == 2 or total == 3 or total == 12:",
        "d": "if total == 2 or 3 or 12:",
    }

    def run(stmt, total):
        code = stmt + "\n    result = True\nelse:\n    result = False\n"
        ns = {"total": total}
        try:
            exec(code, ns)
        except SyntaxError as e:
            return f"SyntaxError: {e.msg}"
        return ns["result"]

    print(f"total = {total}")
    for key, stmt in options.items():
        print(key, stmt, "->", run(stmt, total))

    print("\nSweep: which options accept each total?")
    for t in range(2, 13):
        print(t, {k: run(s, t) for k, s in options.items()})


def q10():
    raw = input("Enter username (blank = joseph): ")
    username = raw if raw else "joseph"

    options = {
        "a": "len(username)",
        "b": "username.length()",
        "c": "username.len()",
        "d": "length(username)",
    }

    for key, expr in options.items():
        try:
            print(key, expr, "->", eval(expr, {"username": username}))
        except Exception as e:
            print(key, expr, "->", type(e).__name__ + ":", e)


def q11():
    raw = input("Enter a username to test (blank = jbloggs): ")
    entered = raw if raw else "jbloggs"

    options = {
        "a": "not len(username) < 4 and not len(username) > 8",
        "b": "4 <= len(username) <= 8",
        "c": "len(username) >= 4 or len(username) <= 8",
        "d": "len(username) >= 4 and len(username) <= 8",
    }

    tests = ["root", "joseph", "jbloggs", "joe", "josephbloggs", entered]

    print(f"{'username':<14}" + "".join(f"{k:<8}" for k in options))
    for username in tests:
        row = "".join(f"{str(eval(expr, {'username': username})):<8}" for expr in options.values())
        print(f"{username:<14}{row}")


def q12():
    raw = input("Enter a username to test (blank = jbloggs): ")
    entered = raw if raw else "jbloggs"

    options = {
        "a": "4 <= len(username) <= 8",
        "b": "len(username) >= 4 or len(username) <= 8",
        "c": "not len(username) < 4 and not len(username) > 8",
        "d": "len(username) >= 4 and len(username) <= 8",
    }

    tests = ["root", "joseph", "jbloggs", "joe", "josephbloggs", entered]

    print(f"{'username':<14}" + "".join(f"{k:<8}" for k in options))
    for username in tests:
        row = "".join(f"{str(eval(expr, {'username': username})):<8}" for expr in options.values())
        print(f"{username:<14}{row}")

    # a, c and d should agree for every length. b should not.
    for key in ("b", "c", "d"):
        same = all(
            eval(options["a"], {"username": "x" * n}) == eval(options[key], {"username": "x" * n})
            for n in range(0, 13)
        )
        print(f"option {key} agrees with (a) for lengths 0 to 12:", same)


def q13():
    raw = input("Enter username (blank = root): ")
    first = raw if raw else "root"

    options = {
        "a": "username[0].lower()",
        "b": "username[1].lower()",
        "c": "username[1].islower()",
        "d": "username[0].islower()",
    }

    tests = [first, "Root", "rOot", "Abc"]

    for username in tests:
        print(f"\nusername = {username!r}")
        for key, expr in options.items():
            value = eval(expr, {"username": username})
            print(f"  {key} {expr:<24} -> {value!r:<8} truthy: {bool(value)}")


def q14():
    raw = input("Enter username (blank = root123): ")
    first = raw if raw else "root123"

    options = {
        "a": "username.isalnum()",
        "b": "username.alnum()",
        "c": "username.isalpha()",
        "d": "username.alpha()",
    }

    tests = [first, "root_123", "root", "1234"]

    for username in tests:
        print(f"\nusername = {username!r}")
        for key, expr in options.items():
            try:
                print(f"  {key} {expr:<22} -> {eval(expr, {'username': username})}")
            except Exception as e:
                print(f"  {key} {expr:<22} -> {type(e).__name__}: {e}")


def q15():
    raw = input("Enter username (blank = joseph): ")
    entered = raw if raw else "joseph"

    options = {
        "a": "4 >= len(username) <= 8 or not username[0].islower() or not username.isalnum()",
        "b": "4 >= len(username) <= 8 and not username[0].islower() and not username.isalnum()",
        "c": "4 <= len(username) <= 8 or username[0].islower() or username.isalnum()",
        "d": "4 <= len(username) <= 8 and username[0].islower() and username.isalnum()",
    }

    def reference(u):
        return 4 <= len(u) <= 8 and u[0].islower() and u.isalnum()

    tests = [entered, "joseph", "jbloggs", "j0hn99", "Joseph", "joe", "jo_seph", "josephbloggs", "9lives"]

    print(f"{'username':<14}{'valid?':<8}" + "".join(f"{k:<8}" for k in options))
    matches = {k: True for k in options}
    for username in tests:
        expected = reference(username)
        row = ""
        for key, expr in options.items():
            result = bool(eval(expr, {"username": username}))
            if result != expected:
                matches[key] = False
            row += f"{str(result):<8}"
        print(f"{username:<14}{str(expected):<8}{row}")

    print("\nOption matches the rules for every test username:")
    for key, ok in matches.items():
        print(" ", key, ok)


def q16():
    raw = input("Enter attendance (blank = 0): ")
    attendance = int(raw) if raw else 0

    if attendance:
        print("Students attended class")
    else:
        print("No students attended class")

    print("bool(attendance) is", bool(attendance))


def q17():
    raw = input("Enter value (blank = 10): ")
    value = int(raw) if raw else 10

    if value > 5:
        if value < 15:
            print("In range")
        else:
            print("Too high")
    else:
        print("Too low")

    # Try 3 (Too low), 10 (In range) and 20 (Too high)


def q18():
    import sys
    print("Python", sys.version.split()[0], "(match needs 3.10 or newer)")

    raw = input("Enter a whole number (blank = 3): ")
    n = int(raw) if raw else 3

    # Subject is an expression (n * 2), not just a variable.
    # Patterns: literal alternatives, a literal, and a wildcard.
    match n * 2:
        case 2 | 4:
            print("literal alternatives: 2 or 4")
        case 6:
            print("single literal: 6")
        case _:
            print("wildcard: anything else")

    # Sequence pattern with variable capture (subject is a tuple expression).
    match (n, n + 1):
        case (0, y):
            print(f"sequence with literal 0, y = {y}")
        case (x, y):
            print(f"sequence pattern captured x = {x}, y = {y}")

    # Subject is a string, so it does not have to be an integer.
    match str(n) + "!":
        case "3!" | "4!":
            print("string literal alternatives")
        case [first, *rest]:
            print(f"sequence pattern on a string: first = {first!r}, rest = {rest}")


def q19():
    raw = input("Enter greeting (blank = hello): ")
    greeting = raw if raw else "hello"

    match greeting:
        case "hi":
            print("Hi")
        case "Hello":
            print("Hello")
        case "HELLO":
            print("HELLO")
        case _:
            print("Other")

    # Try "Hello" and "HELLO" too. Matching is case-sensitive.


def q20():
    raw = input("Enter connected, True or False (blank = False): ")
    connected = (raw.strip().lower() == "true") if raw else False

    options = {
        "original": "if connected == False:",
        "a": "if bool(connected) == False:",
        "b": "if connected is False:",
        "c": "if connected not True:",
        "d": "if not connected:",
    }

    def run(stmt, connected):
        code = stmt + "\n    result = 'prints Failed to connect'\nelse:\n    result = 'prints nothing'\n"
        ns = {"connected": connected}
        try:
            exec(code, ns)
        except SyntaxError as e:
            return f"SyntaxError: {e.msg}"
        return ns["result"]

    for value in (connected, not connected):
        print(f"\nconnected = {value}")
        for key, stmt in options.items():
            print(f"  {key:<9}{stmt:<32}-> {run(stmt, value)}")


TESTS = {
    1: q1,
    2: q2,
    3: q3,
    4: q4,
    5: q5,
    6: q6,
    7: q7,
    8: q8,
    9: q9,
    10: q10,
    11: q11,
    12: q12,
    13: q13,
    14: q14,
    15: q15,
    16: q16,
    17: q17,
    18: q18,
    19: q19,
    20: q20,
}


def main():
    choice = input("Question number to run (1-20, blank = all): ").strip()
    if choice:
        if choice.isdigit() and int(choice) in TESTS:
            numbers = [int(choice)]
        else:
            print("Not a question number between 1 and 20.")
            return
    else:
        numbers = list(TESTS)

    for n in numbers:
        print()
        print("=" * 60)
        print(f"QUESTION {n}")
        print("=" * 60)
        TESTS[n]()


main()
