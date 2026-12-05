# Extracted from week-01-python-basics-coderunner-solution.md; see that file for question context.
# Student ID: A00349034

snake_input = input("Enter the variable name in snake_case: ")

words = snake_input.replace("_", " ")
words = words.title()
camel_case = words.replace(" ", "")
camel_case = camel_case[:1].lower() + camel_case[1:]

print(f"The equivalent variable name in camelCase is: {camel_case}")
