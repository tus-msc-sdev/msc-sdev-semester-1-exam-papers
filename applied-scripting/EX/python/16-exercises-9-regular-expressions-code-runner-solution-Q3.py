"""
Answer 3
Reads employees.txt and shows the department with the most employees.
"""

import re

DEPARTMENT_PATTERN = r"\d{7}[A-Za-z]{1,2}\s+\d+\s+(\w+)"


def read_file(filename: str) -> str:
    """Read and return the full contents of the given file."""
    with open(filename, encoding="utf-8") as file:
        return file.read()


def get_departments(contents: str) -> dict[str, int]:
    """Return a dictionary of department names and their employee counts."""
    departments: dict[str, int] = {}
    pattern = re.compile(DEPARTMENT_PATTERN)
    for dept in re.findall(pattern, contents):
        departments[dept] = departments.get(dept, 0) + 1
    return departments


def main() -> None:
    """Main function."""
    filename = "employees.txt"
    contents = read_file(filename)
    departments = get_departments(contents)
    top_dept = max(departments, key=departments.get)
    print(f"Department with most employees: {top_dept}")


if __name__ == "__main__":
    main()
