# Extracted from week-04-functions-coderunner-solution.md; see that file for question context.
def is_valid_username(name):
    """Return True if name has at least 5 characters, only letters and digits, and does not start with a digit."""
    return len(name) >= 5 and name.isalnum() and not name[0].isdigit()

def main():
    """main method"""
    username = input("Enter a username: ")
        while not is_valid_username(username):
        print("Invalid username, try again")
        username = input("Enter a username: ")
    print("Username accepted")
