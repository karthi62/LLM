# AI Ecosystem: AI, ML, DL and NLP

## 1. Introduction

Today I learned about the basic AI ecosystem and the relationship between Artificial Intelligence, Machine Learning, Deep Learning and Natural Language Processing.

The main objective is to understand how these technologies work and when to use them.

## 2. Artificial Intelligence (AI)

Artificial Intelligence is a field of computer science focused on creating computer systems that can perform tasks that normally require human-like intelligence.

### Examples
- Understanding human language.
- Recognizing images.
- Making predictions.
- Solving problems.
- Generating text.

### Real-world example

An intelligent traffic management system can analyze traffic conditions and adjust traffic signals.

## 3. Rule-Based Programming

Rule-based programming means humans define the rules and computers follow those instructions.

### Python example

```python
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")
```

Here, the programmer creates the condition. The computer simply follows it.

**Important:** Rule-based programming does not require Machine Learning.

## 4. Machine Learning (ML)

Machine Learning is a subset of Artificial Intelligence.

It allows computers to learn patterns from examples and use those patterns to make predictions.

### Example: Spam Email Detection

Suppose we provide a computer with 1,000 emails.

- Spam emails are labelled Spam.
- Normal emails are labelled Not Spam.

The computer learns patterns from these examples and predicts whether a new email is spam.

### Four important concepts

1. **Data:** Information provided to the computer.
2. **Features:** Characteristics used to identify patterns.
3. **Labels:** Correct answers associated with training examples.
4. **Prediction:** The result produced for new input.

## 5. Deep Learning (DL)

Deep Learning is a subset of Machine Learning.

It uses artificial neural networks with multiple layers to learn complex patterns.

### Example: Cat Image Recognition

A Deep Learning model can learn visual patterns from many cat and non-cat images.

A simplified neural network contains:

1. Input layer.
2. Hidden layers.
3. Output layer.

Deep Learning is useful for complex tasks such as image recognition, speech recognition and language processing.

## 6. Natural Language Processing (NLP)

NLP stands for Natural Language Processing.

It is a field concerned with enabling computers to process and work with human language.

### Examples

- Text classification.
- Text extraction.
- Language translation.
- Text generation.
- Text summarization.
- Question answering.

### Example: Resume Skill Extraction

Input:

"I have 2 years of experience in Python. I also know SQL and Java."

Output:

```python
{
    "skills": ["Python", "SQL", "Java"]
}
```

This is an NLP task because the application processes human language.

## 7. Relationship Between AI, ML, DL and NLP

- AI is the broad field of intelligent computer systems.
- ML is a subset of AI.
- DL is a subset of ML.
- NLP is a field focused on human language.

NLP can use rule-based programming, Machine Learning, Deep Learning and Large Language Models.

## 8. Difference Between These Technologies

| Technology | Meaning | Example |
|---|---|---|
| AI | Intelligent computer systems | Intelligent traffic management |
| ML | Learning patterns from data | Spam detection |
| DL | Learning using multi-layer neural networks | Image recognition |
| NLP | Processing human language | Resume skill extraction |

## 9. When Should We Use AI?

Not every problem requires AI.

| Problem | Suitable Approach |
|---|---|
| Adding two numbers | Python |
| Calculating salary | Python |
| Checking age eligibility | Python |
| Spam email prediction | Machine Learning |
| Image recognition | Deep Learning |
| Resume skill extraction | NLP |
| Document summarization | LLM |

**Important:** Always choose the simplest suitable solution. Use ordinary programming when fixed rules are sufficient.

## 10. What I Learned Today

- Difference between ordinary programming and AI.
- Meaning of Artificial Intelligence.
- How Machine Learning learns from examples.
- What data, features, labels and predictions mean.
- How Deep Learning uses neural networks.
- What Natural Language Processing does.
- How AI, ML, DL and NLP are connected.
- When ordinary Python programming is better than AI.

## 11. Conclusion

Today I understood the basic AI ecosystem and how different technologies solve different problems.

I also implemented a rule-based customer support message classifier using Python.

**Next: Day 02 - LLM Fundamentals: What a Model Is.**
