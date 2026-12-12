"""
Answer 1
Checks a PPSN or SWIN and output which format it is.
"""

import re


def get_ppsn_message(ppsn: str) -> str:
    """Return a validation message for the given PPSN or SWIN string."""
    is_valid_pre_2012_ppsn = re.fullmatch(r"\d{7}[A-Za-z]", ppsn)
    is_valid_post_2013_ppsn = re.fullmatch(r"\d{7}[A-Za-z]{2}", ppsn)
    is_valid_swin = re.fullmatch(r"\d{6}[A-Za-z]?", ppsn)

    if is_valid_post_2013_ppsn:
        return "Valid PPSN 2013-present"
    if is_valid_pre_2012_ppsn:
        return "Valid PPSN up to 2012"
    if is_valid_swin:
        return "Valid SWIN pre-1979"
    return "Not a valid PPSN or SWIN"


def main() -> None:
    """Main function."""
    ppsn = input("Enter the PPSN/SWIN: ")
    print(get_ppsn_message(ppsn))


if __name__ == "__main__":
    main()
