# Extracted from week-02-decisions-coderunner-solution.md; see that file for question context.
hours = float(input("Enter hours worked this week: "))
rate = float(input("Enter hourly rate of pay: "))

if hours <= 35:
    pay = hours * rate
else:
    pay = 35 * rate + (hours - 35) * rate * 1.5

print(f"Weekly pay is {pay:.2f}")
