# Extracted from week-02-decisions-coderunner-solution.md; see that file for question context.
age = int(input("Enter your age: "))
status = input("Enter your marital status: ")

if 18 <= age <= 35 and status.lower() == "single":
    print("You are suitable for the TV show")
else:
    print("You are not suitable for the TV show")
