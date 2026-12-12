# Extracted from week-05-data-structures-coderunner-solution.md; see that file for question context.
print("\nLetter Frequency")
for letter,frequency in zip(ascii_lowercase,frequencies):
    print(f"{letter:^5}{frequency:^9}")
