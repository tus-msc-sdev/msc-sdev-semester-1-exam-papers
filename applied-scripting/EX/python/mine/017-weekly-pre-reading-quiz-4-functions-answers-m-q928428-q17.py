"""Q17: which docstring forms are syntactically valid for calc_area()?"""

import ast

options = {
    "1: 'text'": "'Calculate the area of a shape'",
    "2: '''text'''": "'''Calculate the area of a shape'''",
    "3: \"text\"": '"Calculate the area of a shape"',
    "4: \"\"text\"\"": '""Calculate the area of a shape""',
    "5: \"\"\"text\"\"\"": '"""Calculate the area of a shape"""',
    "6: \"\"\"text'''": '"""Calculate the area of a shape\'\'\'',
}

valid = 0
for label, docstring in options.items():
    source = f"def calc_area():\n    {docstring}\n"
    try:
        tree = ast.parse(source)
        func = tree.body[0]
        doc = ast.get_docstring(func)
        print(f"VALID   {label:20} -> docstring = {doc!r}")
        valid += 1
    except SyntaxError as err:
        print(f"INVALID {label:20} -> SyntaxError: {err.msg}")

print(f"\nSyntactically valid docstring forms: {valid}")
