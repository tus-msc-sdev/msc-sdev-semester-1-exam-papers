# Extracted from week-01-python-basics-coderunner-solution.md; see that file for question context.
# Question 4 - Convert Feet and inches to metres
# Student ID: A00349034

INCHES_PER_FOOT = 12
CM_PER_INCH = 2.54
CM_PER_METRE = 100

feet = float(input("Enter the number of feet: "))
inches = float(input("Enter the number of inches: "))

total_inches = feet * INCHES_PER_FOOT + inches
centimetres = total_inches * CM_PER_INCH
metres = centimetres / CM_PER_METRE

print(f"The distance in metres is {metres:.4f} metres")
