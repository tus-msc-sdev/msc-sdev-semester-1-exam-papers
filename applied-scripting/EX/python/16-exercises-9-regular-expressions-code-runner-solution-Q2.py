"""
Answer 2
Reads employees.txt and shows the PPSN with the highest salary.
"""

import re

PPSN_SALARY_PATTERN = r"(\d{7}[A-Za-z]{1,2})\s+(\d+)"


def read_file(filename: str) -> list[str]:
    """Read and return lines from the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.readlines()


def process_line(line: str, pattern: re.Pattern) -> tuple[str, int] | None:
    """Extract PPSN and salary from a line; return None if no match."""
    match = re.search(pattern, line)
    if match:
        return match.group(1), int(match.group(2))
    return None


def calculate_salaries(filename: str) -> dict[str, int]:
    """Return a dictionary of PPSN to salary from the given file."""
    salaries: dict[str, int] = {}
    pattern = re.compile(PPSN_SALARY_PATTERN)
    for line in read_file(filename):
        result = process_line(line, pattern)
        if result:
            ppsn, salary = result
            salaries[ppsn] = salary
    return salaries


def main() -> None:
    """Main function."""
    filename = "employees.txt"
    salaries = calculate_salaries(filename)
    top_ppsn = max(salaries, key=salaries.get)
    print(f"PPSN of employee with the highest salary: {top_ppsn}")


if __name__ == "__main__":
    main()
