# LLM Sampling, Hallucinations and Output Validation

## Learning Objectives

- Understand how LLM generation settings influence responses.
- Understand temperature, top-k and top-p sampling.
- Understand hallucinations and LLM limitations.
- Learn why LLM outputs need validation.
- Understand basic production-level reliability principles.

## 1. Temperature

Temperature controls randomness during token selection.

- Low temperature: More predictable and consistent responses.
- High temperature: More variation and creativity.
- Temperature 0: Generally favors the most likely next token.

**Important:** Low temperature does not guarantee factual accuracy.

## 2. Top-k Sampling

Top-k limits the number of eligible next-token choices.

Example:

- Top-k = 3.
- Only the three highest-probability tokens remain eligible.

**Remember:** Top-k controls the number of eligible choices.

## 3. Top-p Sampling

Top-p, also called nucleus sampling, selects tokens based on cumulative probability.

Example:

- Top-p = 0.90.
- The model considers the smallest group of highest-probability tokens whose cumulative probability reaches 90%.

The number of eligible tokens can vary depending on the probability distribution.

**Remember:** Top-p controls the cumulative probability threshold, not a fixed number of tokens.

## 4. Temperature vs Top-k vs Top-p

| Parameter   | What it controls                 |
| ----------- | -------------------------------- |
| Temperature | Randomness of token selection    |
| Top-k       | Number of eligible tokens        |
| Top-p       | Cumulative probability threshold |

These settings influence generation behavior, not factual correctness.

## 5. LLM Hallucinations

An LLM hallucination occurs when a model generates false, fabricated or unsupported information that may sound convincing.

### Common Causes

1. Missing knowledge.
2. Outdated knowledge.
3. Insufficient context.
4. Ambiguous questions.
5. Generating plausible text without verifying facts.

### Ways to Reduce Hallucinations

- Ground responses in reliable information.
- Provide clear instructions.
- Retrieve relevant information from trusted sources.
- Validate generated outputs.
- Apply human review for important decisions.

**Remember:** An LLM is a prediction engine, not a truth engine.

## 6. LLM Limitations

### Context Window

An LLM can process only a limited amount of context at once.

### Knowledge Freshness

The model may not know recent information without external data.

### Mathematical Reliability

An LLM can generate incorrect calculations.

### Inconsistency

Similar questions can produce different responses.

### Hallucinations

The model can generate unsupported or fabricated information.

### Confidence

A confident answer does not prove that the information is correct.

## 7. Output Validation

Output validation checks whether an LLM response meets application requirements before it is used.

### A. Format Validation

Checks whether the generated output follows the expected data type and structure.

Example:

- `1050.00` – valid numeric format.
- `"unknown"` – invalid when a number is required.
- `-1050.00` – invalid if negative totals are prohibited.

### B. Evidence Validation

Checks whether generated information matches a trusted source.

Example invoice:

| Field    |  Amount |
| -------- | ------: |
| Subtotal | 1000.00 |
| Tax      |   50.00 |
| Total    | 1050.00 |

If the LLM returns `1000.00` as the total:

- Format validation: Pass.
- Evidence validation: Fail.

**Remember:** Valid format does not mean correct information.

## 8. Production-Level Validation Flow

1. Receive user input.
2. Provide relevant context to the LLM.
3. Generate a response.
4. Validate output format and required fields.
5. Verify important information against trusted evidence.
6. Accept, reject, retry, request clarification or send for human review.

When information is missing, the application should acknowledge it instead of inventing an answer.

## 9. Important Production Principles

1. Consistency does not guarantee accuracy.
2. Temperature does not control truthfulness.
3. Top-k and top-p control token selection, not factual correctness.
4. Never blindly trust LLM output.
5. Validate format and evidence separately.
6. Use trusted sources for verification.
7. Handle missing or invalid information safely.
8. Validation reduces risk but does not guarantee correctness.

## 10.Key Takeaways

- Temperature influences randomness.
- Top-k controls the number of eligible token choices.
- Top-p controls cumulative probability.
- Hallucinations are a major LLM reliability challenge.
- LLMs have context, knowledge and reasoning limitations.
- Output validation is essential for reliable applications.
- Production applications need more than just LLM-generated answers.

**Core Principle:**

The LLM generates. The application validates. Trusted evidence supports the answer.

## Completion Checklist

- [x] Understand temperature.
- [x] Understand top-k sampling.
- [x] Understand top-p sampling.
- [x] Understand the differences between sampling parameters.
- [x] Understand hallucinations.
- [x] Understand LLM limitations.
- [x] Understand format validation.
- [x] Understand evidence validation.
- [x] Understand production-level output validation.
