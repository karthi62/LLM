# Project: Customer Support Message Classifier

print("===================================")
print(" CUSTOMER SUPPORT CLASSIFIER")
print("===================================")

message = input("\nEnter your support message: ")

# Convert message into lowercase
message = message.lower()

# Classify the message using predefined rules

if any(word in message for word in ["login", "log in", "password", "account"]):
    print("\nCategory: Account Support")

elif any(word in message for word in ["payment", "paid", "transaction"]):
    print("\nCategory: Payment Issue")

elif any(word in message for word in ["refund", "money back", "return"]):
    print("\nCategory: Refund Request")

elif any(word in message for word in ["slow", "crash", "error", "bug"]):
    print("\nCategory: Technical Issue")

else:
    print("\nCategory: General Support")

print("\nThank you for contacting support!")
