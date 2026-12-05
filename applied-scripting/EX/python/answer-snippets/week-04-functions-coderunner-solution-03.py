# Extracted from week-04-functions-coderunner-solution.md; see that file for question context.
def camel_to_snake(identifier):
    """Convert a camelCase identifier to snake_case."""
    snake_name = ""
    for character in identifier:
        if character.isupper():
            if snake_name != "":
                snake_name = snake_name + "_"
            snake_name = snake_name + character.lower()
        else:
            snake_name = snake_name + character
    return snake_name
