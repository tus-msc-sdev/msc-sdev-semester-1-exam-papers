# Extracted from week-04-functions-coderunner-solution.md; see that file for question context.
def calc_luhn_sum(digits):
    """Return the Luhn sum of a string of digits.

    Working from the right, every second digit (starting with the second
    from the right) is doubled. A doubled value over 9 has 9 subtracted,
    which is the same as adding its two digits. All the values are added up.
    """
    total = 0
    position = 0
    for character in digits[::-1]:
        value = int(character)
        if position % 2 == 1:
            value = value * 2
            if value > 9:
                value = value - 9
        total = total + value
        position = position + 1
    return total


def is_valid_sin(sin):
    """Return True if sin is a valid Canadian SIN: 9 digits with a Luhn sum divisible by 10."""
    if len(sin) != 9 or not sin.isdigit():
        return False
    return calc_luhn_sum(sin) % 10 == 0
