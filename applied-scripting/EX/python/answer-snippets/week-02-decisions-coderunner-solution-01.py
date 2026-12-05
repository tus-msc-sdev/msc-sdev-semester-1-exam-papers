# Extracted from week-02-decisions-coderunner-solution.md; see that file for question context.
ppsn = input("Enter the PPSN: ")

digits = ppsn[:7]
letter = ppsn[7:]

if len(ppsn) == 8 and digits.isdigit() and letter.isalpha():
    print("PPSN is Valid")
else:
    print("PPSN is not valid")
