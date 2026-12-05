"""Worked answer: Applied Scripting 2024/25 Semester 2, Sample Question 1 (IMO numbers).

There is no official solution for this question.
Unit tests:        python -m pytest -v 2024-25-s2-sample.py
Timing (1c):       python 2024-25-s2-sample.py
"""
import pytest


# ---------------------------------------------------------------- Part (a)

def is_correct_imo_check_digit(digits):
    """
    Check the check digit of the seven digits of an IMO number.

    Each of the first six digits is multiplied by 7, 6, 5, 4, 3 and 2 in turn,
    from left to right; the rightmost digit of the sum must equal the seventh digit.

    Parameters
    ----------
    digits : str
        The seven digits of an IMO number, e.g. "9074729".

    Returns
    -------
    bool
        True if the check digit is correct, False otherwise.
    """
    total = 0
    for position in range(6):
        total += int(digits[position]) * (7 - position)
    return total % 10 == int(digits[6])


def is_valid_imo_number(imo_number):
    """
    Check whether a string is a valid IMO number: the letters "IMO" followed by
    seven digits whose check digit is correct.

    Parameters
    ----------
    imo_number : str
        The IMO number to check, e.g. "IMO9074729".

    Returns
    -------
    bool
        True if the IMO number is valid, False otherwise.
    """
    digits = imo_number[3:]
    return (imo_number.startswith("IMO") and len(digits) == 7 and digits.isdigit()
            and is_correct_imo_check_digit(digits))


# ---------------------------------------------------------------- Part (b)
# In a separate file this starts with
#   import pytest
#   from imo import is_correct_imo_check_digit, is_valid_imo_number

def test_check_digit_correct():
    assert is_correct_imo_check_digit("9074729") is True


def test_check_digit_wrong():
    assert is_correct_imo_check_digit("9074728") is False


def test_valid_imo_number():
    assert is_valid_imo_number("IMO9074729") is True


def test_wrong_check_digit():
    assert is_valid_imo_number("IMO9074728") is False


def test_too_many_digits():
    assert is_valid_imo_number("IMO19074729") is False


def test_wrong_letters():
    assert is_valid_imo_number("INO9074729") is False


# Part (b)(iii), in the test file:
#   if __name__ == "__main__":
#       pytest.main([__file__, "-v"])


# ---------------------------------------------------------------- Part (c)

def time_check_digit():
    from time import perf_counter

    start = perf_counter()
    is_correct_imo_check_digit("9074729")
    end = perf_counter()
    print(f"is_correct_imo_check_digit took {end - start:.8f} seconds")
    return end - start


if __name__ == "__main__":
    time_check_digit()
