"""
This module contains solutions to the exercises in
the "User Defined Functions" section of the Applied Scripting course.
"""


def calc_final_amount(rate, time, principal=100):
    """Return the final amount using Simple Interest: A = P(1 + rt/100).

    Args:
        rate (float): The interest rate as a percentage per year.
        time (int): The time in years.
        principal (int, optional): The initial amount. Defaults to 100.

    Returns:
        float: The final amount.
    """
    return principal * (1 + rate * time / 100)


GAP = 2  # every second digit from the right is doubled
MAX_DIGIT = 9  # a doubled value over this has 9 subtracted


def calc_luhn_sum(digits):
    """Return the Luhn sum of a string of digits.

    Working from the right, every second digit (starting with the second
    from the right) is doubled. A doubled value over 9 has 9 subtracted,
    which is the same as adding its two digits. All the values are added up.

    Args:
        digits (str): A string of digits.

    Returns:
        int: The Luhn sum of the digits.
    """

    sum_total = 0
    for position, value in enumerate(map(int, digits[::-1])):
        if position % GAP == 1:
            value *= GAP
            if value > MAX_DIGIT:
                value -= MAX_DIGIT
        sum_total += value
    return sum_total


SIN_LENGTH = 9
LUHN_DIVISOR = 10


def is_valid_sin(sin):
    """Return True if sin is a valid Canadian SIN

    9 digits with a Luhn sum divisible by 10.

    Args:
        sin (str): A string of digits representing a Canadian SIN.

    Returns:
        bool: True if the SIN is valid, False otherwise.
    """
    if len(sin) != SIN_LENGTH or not sin.isdigit():
        return False
    return calc_luhn_sum(sin) % LUHN_DIVISOR == 0


def camel_to_snake(identifier):
    """
    Convert a camelCase identifier to snake_case.

    Args:
        identifier (str): The camelCase identifier to convert.

    Returns:
        str: The converted snake_case identifier.
    """

    snake_name = ""
    for character in identifier:
        if character.isupper() and snake_name != "":
            snake_name += "_"
        snake_name += character.lower()
    return snake_name


MIN_LENGTH = 5


def is_valid_username(name):
    """
    Return True if name has at least 5 characters, only letters and digits,
    and does not start with a digit.

    Args:
        name (str): The username to validate.

    Returns:
        bool: True if the username is valid, False otherwise.
    """

    return len(name) >= MIN_LENGTH and name.isalnum() and not name[0].isdigit()


def main():
    """Run the main program."""
    username = input("Enter a username: ")
    while not is_valid_username(username):
        print("Invalid username, try again")
        username = input("Enter a username: ")
    print("Username accepted")


if __name__ == "__main__":
    main()
