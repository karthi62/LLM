LLM Architecture and Text Generation

Status: Completed
Goal: Understand how an LLM generates text and use that knowledge to design and debug applications.

1. Generation pipeline

Input text → Tokens → Token IDs → Embeddings
    → Transformer blocks → Logits → Probabilities
    → Select next token → Append and repeat

2. Core concepts

Concept| What to remember
Tokenization| Splits text into tokens. One word can contain multiple tokens.
Token ID| Identifies a token in the vocabulary.
Embedding| Represents a token as a learned numerical vector.
Position| Gives the model information about token order.
Self-attention| Combines information from available tokens.
Feed-forward network| Processes each token’s representation.
Logits| Raw scores for possible next tokens.
Softmax| Converts scores into probabilities.
Autoregressive generation| Selects one token at a time and repeats.

3. Attention: Q, K, V

Think of searching a library:

- Query (Q): What information am I looking for?
- Key (K): What can I match against the query?
- Value (V): What information can I contribute?

Attention compares queries with keys, then uses the resulting weights to combine values.

4. Sampling

Setting| Purpose
Temperature| Controls how concentrated or spread out the probabilities are.
Top-k| Limits selection to the k most probable tokens.
Top-p| Keeps the smallest set of top-ranked tokens that reaches a probability threshold.

Lower temperature generally makes output more consistent. It does not guarantee accuracy.

5. Application design

- Context window: Budget tokens for instructions, history, documents and the response.
- Cost and latency: Avoid unnecessary input and output tokens.
- Accuracy: Validate important outputs. Use Python for exact calculations when possible.
- Debugging: Check original data → extracted data → prompt → raw LLM response → final output.

6. Example: AI Resume Analyzer

A resume lists two years of Java experience and two years of Python experience. The LLM reports four years of Python experience.

Correct answer: Two years.

Investigation: Check whether extraction combined the roles, whether the prompt asked for Python only, and whether the raw LLM response was wrong.

Improvement: Extract each role and its dates separately, then calculate experience in Python.

7. Completion checklist

- [x] Understand the core architecture.
- [x] Understand next-token generation and sampling.
- [x] Complete the 10-question assessment.
- [x] Apply the concepts to debugging an LLM application.
