# Extracted from week-04-functions-coderunner-solution.md; see that file for question context.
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
