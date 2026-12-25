# Reusable message generation using functions

def generate_message(name, goal):
    """Generate a personalized learning message."""

    template = (
        "Hello, {name}!\n"
        "Your learning goal is {goal}."
    )

    # Insert dynamic values into the template
    message = template.format(name=name, goal=goal)

    return message

# Execute the program
if __name__ == "__main__":
    result = generate_message("Alex", "Python programming")
    print(result)
