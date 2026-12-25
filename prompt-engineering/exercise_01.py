# String templates and dynamic values

template = (
    "Dear {name},\n\n"
    "I am applying for the {position} position.\n"
    "My experience: {experience}."
)

# Insert dynamic values into the template
message = template.format(
    name="Alex",
    position="Python Developer",
    experience="2 years"
)

# Display the generated message
print(message)
