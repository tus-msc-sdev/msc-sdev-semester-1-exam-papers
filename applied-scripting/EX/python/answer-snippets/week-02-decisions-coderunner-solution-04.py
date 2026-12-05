# Extracted from week-02-decisions-coderunner-solution.md; see that file for question context.
total = float(input("Enter total space: "))
used = float(input("Enter amount used: "))

if used > total:
    print("Invalid input")
else:
    percent_free = 100 * (total - used) / total
    print(f"The percentage free space is {percent_free:.1f}%")
    if used == total:
        print("Warning: system full")
    elif percent_free < 5:
        print("Warning, low disk space")
    else:
        print("System has sufficient disk space")
