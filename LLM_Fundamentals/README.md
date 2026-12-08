# LLM Fundamentals: What Is a Model?

## Overview
focuses on understanding the fundamentals of Large Language Models (LLMs), how they work, and how they generate responses.

## Learning Objectives
- Understand what an LLM is.
- Understand next-token prediction.
- Differentiate between training and inference.
- Understand pretraining and instruction tuning.
- Understand the difference between a model, API, SDK, and application.
- Understand context, context window, and tokenization.
- Learn about hosted closed models and open-weight models.
- Understand why fluent AI responses are not always correct.

## 1. What Is an LLM?

A Large Language Model (LLM) is an AI model trained on large amounts of text data to learn patterns in language.

It generates responses by predicting the next token based on the tokens it has already received.

## 2. Next-Token Prediction

LLMs generate text one token at a time.

Example:

Input: I love learning

Possible next tokens:
- Python – 0.70
- Java – 0.20
- English – 0.10

The model predicts a likely next token and continues generating the response.

## 3. Training vs Inference

### Training
- The model learns patterns from training data.
- Its internal parameters (weights) are adjusted.
- Training improves the model's ability to make predictions.

### Inference
- A user provides input.
- The input is converted into tokens.
- The trained model processes the tokens.
- The model predicts and generates the response.

## 4. Pretraining vs Instruction Tuning

**Pretraining:** The model learns general language patterns from large datasets.

**Instruction Tuning:** The model is further trained to follow instructions and respond helpfully.

## 5. Model vs API vs SDK vs Application

- **Model:** The trained AI system that generates responses.
- **API:** An interface that allows applications to communicate with a model.
- **SDK:** A software development kit that simplifies working with an API.
- **Application:** The actual software built using these components.

## 6. Context, Context Window and Tokenization

**Context:** Information that helps the model understand the current question, including relevant instructions and previous messages.

**Context Window:** The maximum number of tokens a model can process in a request, including input and generated output.

**Tokenization:** The process of converting text into smaller units called tokens. These are mapped to numerical token IDs before model processing.

## 7. Hosted Closed Models vs Open-Weight Models

**Hosted Closed Models:**
- Accessed through a provider.
- Model weights are not publicly available.
- Often accessed using APIs.

**Open-Weight Models:**
- Model weights are publicly available under the applicable license.
- Can be downloaded and run in supported environments.
- Offer more control over deployment and customization.

## 8. LLM vs Search Engine vs Database vs Classifier

| System | Main Purpose |
|---|---|
| LLM | Generates text and processes language |
| Search Engine | Finds relevant information |
| Database | Stores and retrieves structured information |
| Classifier | Assigns categories to input data |

## 9. Important Limitation

Fluent AI responses are not always correct.

An LLM can:
- Generate incorrect information.
- Produce outdated information.
- Make reasoning mistakes.
- Generate convincing but fabricated answers.

Always verify important information.

## 10. LLM Inference Workflow

1. User enters a question.
2. Input text is tokenized.
3. Tokens are converted into numerical token IDs.
4. The trained model processes the input.
5. The model calculates scores for possible next tokens.
6. A next token is selected.
7. The process repeats until the response is generated.

## 11. Model-Selection Checklist

Example: Customer Support Chatbot

| Factor | Requirement |
|---|---|
| Task | Answer customer questions and solve basic problems |
| Privacy | Handle customer details securely |
| Latency | Fast responses |
| Budget | Low-cost API usage |
| Context | Understand previous conversation messages |
| Modalities | Text input and text output |

## 12. Python Practical – Next-Token Prediction Simulation

The following program demonstrates a simplified next-token prediction process using manually created probabilities.

**Note:** This is a Python simulation, not a real LLM.

```python
text = "I love learning"

probabilities = {
    "Python": 0.70,
    "Java": 0.20,
    "English": 0.10
}

print(f"Starting text: {text}")

print("\\nPossible next tokens:")

for token, probability in probabilities.items():
    print(f"Token: {token}, Probability: {probability}")

next_token = max(probabilities, key=probabilities.get)

text += " " + next_token

print("Generated text:", text)
```

### Expected Output

```text
Starting text: I love learning

Possible next tokens:
Token: Python, Probability: 0.7
Token: Java, Probability: 0.2
Token: English, Probability: 0.1

Generated text: I love learning Python
```

### Important Python Concept

`max(probabilities, key=probabilities.get)`

- `max()` finds the maximum.
- `probabilities` is a dictionary.
- `key=probabilities.get` tells Python to compare dictionary values.
- It returns the key with the highest value.

## 13. Final Assessment

1. What changes inside a model during training?
2. What happens during inference?
3. Why is an API different from a model?

### Key Takeaways

- Training adjusts model parameters.
- Inference uses a trained model to generate responses.
- LLMs predict the next token.
- Tokenization converts text into tokens.
- Context provides relevant information.
- Context window defines the available token capacity.
- APIs enable communication between applications and models.

## Status

**Completed**

Topics covered:
- LLM fundamentals
- Training and inference
- Next-token prediction
- Context and context window
- Tokenization
- Model-selection checklist
- Python next-token simulation
- Final assessment

---

**Learning Journey:** 20-Day LLM Learning Plan  
**Day:** 02  
**Topic:** LLM Fundamentals
