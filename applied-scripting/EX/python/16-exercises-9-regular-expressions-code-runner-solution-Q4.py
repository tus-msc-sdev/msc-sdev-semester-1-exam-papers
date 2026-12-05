"""
Answer 4
Reads an access log and shows how many times each status code appears.
"""

import re

STATUS_CODE_PATTERN = r'HTTP/1\.[01]" (\d{3})'


def read_file(filename: str) -> list[str]:
    """Read and return lines from the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.readlines()


def count_status_code(
    line: str, pattern: re.Pattern, status_codes: dict[str, int]
) -> None:
    """Match a status code in the line and update the frequency dictionary."""
    match = re.search(pattern, line)
    if match:
        code = match.group(1)
        status_codes[code] = status_codes.get(code, 0) + 1


def get_status_codes(filename: str) -> dict[str, int]:
    """Return a dictionary of status codes with frequencies from the file."""
    status_codes: dict[str, int] = {}
    pattern = re.compile(STATUS_CODE_PATTERN)
    for line in read_file(filename):
        count_status_code(line, pattern, status_codes)
    return status_codes


def print_frequencies(status_codes: dict[str, int]) -> None:
    """Print each status code and its frequency, sorted by code."""
    print("Code Frequency")
    for code in sorted(status_codes):
        print(f"{str(code):6} {status_codes[code]:>6}")


def main() -> None:
    """Main function."""
    filename = input("Enter the filename: ")
    status_codes = get_status_codes(filename)
    print_frequencies(status_codes)


if __name__ == "__main__":
    main()
