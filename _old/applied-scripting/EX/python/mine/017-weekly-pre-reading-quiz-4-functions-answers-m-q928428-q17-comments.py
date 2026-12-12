"""
Test Comments

Outputs

1 - This uses one single quote at each end
2 - This uses three single quotes at each end
3 - This uses one double quote at each end
4 - This uses three double quotes at each end
None

"""


def one_single_quote():
    '1 - This uses one single quote at each end'
    return 1


def three_single_quotes():
    '''2 - This uses three single quotes at each end'''
    return 2


def one_double_quote():
    "3 - This uses one double quote at each end"
    return 3


def two_double_quote():
    # ""4 - This uses two double quote at each end""
    # Invalid syntax, so commented out
    return 4


def three_double_quotes():
    """5 - This uses three double quotes at each end"""
    return 5


def three_double_quotes_three_single_quotes():
    # """6 - This uses three double quotes at each end
    # and three single quotes at each end'''
    # Invalid syntax, so commented out
    return 6


def nothing():
    return 7


# Print each method's docstring
print(one_single_quote.__doc__)
print(two_double_quote.__doc__)
print(three_single_quotes.__doc__)
print(one_double_quote.__doc__)
print(three_double_quotes.__doc__)
print(three_double_quotes_three_single_quotes.__doc__)
print(nothing.__doc__)

