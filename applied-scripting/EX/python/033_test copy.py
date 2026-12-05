"""Work out someone's next birthday from their date of birth."""


import calendar
from datetime import date, datetime, timedelta


def is_february_29(a_date: date) -> bool:
    """Return True if the date is 29 February."""
    february = 2
    last_day = 29

    return a_date.month == february and a_date.day == last_day


def get_date_in_year(prior_date: date, target_year: int) -> date:
    """Return the same day and month as a prior date, in the target year."""
    # In a non-leap year, 29 February becomes 1 March, as in Irish law.
    if is_february_29(prior_date) and not calendar.isleap(target_year):
        return date(target_year, 2, 28) + timedelta(days=1)

    return prior_date.replace(year=target_year)


def get_date_this_year(prior_date: date) -> date:
    """Return the same day and month as a prior date, in the current year."""
    return get_date_in_year(prior_date, date.today().year)


def get_next_anniversary(prior_date: date) -> date:
    """Return the next occurrence of a prior date's day and month, today or later."""
    date_this_year = get_date_this_year(prior_date)

    if date_this_year >= date.today():
        return date_this_year

    return get_date_in_year(prior_date, date.today().year + 1)


def get_next_birthday(dob_string: str) -> str:
    """Return the next birthday, as dd/mm/YYYY, for a date of birth in dd/mm/YYYY."""
    date_format = "%d/%m/%Y"

    date_of_birth = datetime.strptime(dob_string, date_format).date()
    next_birthday = get_next_anniversary(date_of_birth)

    return next_birthday.strftime(date_format)
