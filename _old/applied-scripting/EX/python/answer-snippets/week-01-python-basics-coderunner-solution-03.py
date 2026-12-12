# Extracted from week-01-python-basics-coderunner-solution.md; see that file for question context.
# Question 3 - Username from full name
# Student ID: A00349034

fullname = input("Enter your first and last names, separated by a space: ")
firstname, lastname = fullname.split()

username = (firstname + lastname[0]).lower()

print(f"Your username is: {username}")
