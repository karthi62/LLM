text = "I love learning"
probabilities = {
    "Python": 0.70,
    "Java": 0.20,
    "English": 0.10
}
print(f"Starting text: {text}")
print("\nPossible next tokens:")
for token,probability in probabilities.items():
    print(f"Token: {token}, Probability: {probability}")
next_token = max(probabilities, key=probabilities.get)
text += " " + next_token
print("Generated text:", text)
