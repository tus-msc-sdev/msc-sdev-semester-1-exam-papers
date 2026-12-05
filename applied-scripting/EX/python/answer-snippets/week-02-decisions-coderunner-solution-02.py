# Extracted from week-02-decisions-coderunner-solution.md; see that file for question context.
price = float(input("Enter price of the item: "))
category = input("Enter VAT category: ")

name = category.lower()
if name == "standard":
    rate = 0.23
elif name == "reduced":
    rate = 0.135
elif name == "lower":
    rate = 0.09
elif name == "livestock":
    rate = 0.048
elif name == "exempt":
    rate = 0.0
else:
    rate = None

if rate is None:
    print("Invalid VAT category")
else:
    vat = price * rate
    total = price + vat
    print(f"VAT due is {vat:.2f}")
    print(f"Total price including VAT is {total:.2f}")
