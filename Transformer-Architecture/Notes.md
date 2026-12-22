LLM Internal Architecture and Text Generation

1. Learning objectives

By the end of Day 3, I should understand:

- How an LLM processes a user's input.
- How text becomes tokens and token IDs.
- How embeddings represent tokens numerically.
- Why positional information is necessary.
- How self-attention works using Query, Key and Value.
- How transformer blocks process information.
- How logits become probabilities.
- How an LLM generates text one token at a time.
- How these concepts help me design and debug real LLM applications.

---

2. Complete LLM processing pipeline

User Input
    ↓
Tokenization
    ↓
Token IDs
    ↓
Token Embeddings + Positional Information
    ↓
Transformer Blocks
    ├── Self-Attention (Q, K, V)
    ├── Feed-Forward Network
    ├── Residual Connections
    └── Normalization
    ↓
Output Projection
    ↓
Logits
    ↓
Probability Distribution
    ↓
Token Selection
    ↓
Next Token
    ↓
Repeat Until Generation Stops
    ↓
Final Response

Example

Input:

Python is a programming

Possible output:

language.

The LLM generates the continuation by repeatedly calculating which token is likely to come next.

Important: The model does not normally generate the entire response in one step.

---

3. Tokenization

What is tokenization?

Tokenization is the process of breaking text into smaller units called tokens.

A token can represent:

- A complete word
- Part of a word
- Punctuation
- A number or part of a number
- Whitespace combined with text

Example

Input:
I love programming.

Possible tokens:
["I", " love", " programming", "."]

Actual token boundaries depend on the tokenizer.

Why is tokenization necessary?

LLMs process numerical representations rather than raw text. Tokenization converts text into units that the model can represent numerically.

What is a tokenizer?

A tokenizer is a component that converts text into tokens and token IDs.

Different models may use different tokenizers.

What is a token ID?

A token ID is an integer associated with a token in the tokenizer's vocabulary.

Text → Token → Token ID

Illustrative example:

Token| Example ID
I| 40
love| 3021
programming| 8756
.| 13

These IDs are illustrative, not actual tokenizer results.

Why does this matter for application development?

Tokenization affects:

- API input and output costs.
- Context window usage.
- Maximum document size.
- Response generation length.
- Application latency.

Real-world application

Suppose I build an AI Resume Analyzer.

Before sending a resume to the LLM, I should:

1. Extract the resume text.
2. Estimate or calculate its token count.
3. Check the model's context limit.
4. Reserve enough space for the response.
5. Handle documents that exceed the available limit.

Permanent mental model: Tokens are the units of text the model processes. Words and tokens are not always the same.

---

4. Context window

What is a context window?

The context window is the amount of tokenized information a model can consider during a generation request, subject to the model's limits.

It can include:

- System instructions
- User messages
- Conversation history
- Documents
- Tool results
- Generated output

Example

Assume a model has a context window of 16,000 tokens.

Component| Tokens
System instructions| 500
Conversation history| 2,000
Resume| 6,000
User question| 500
Reserved output| 2,000
Total| 11,000

Remaining capacity:

16,000 - 11,000 = 5,000 tokens

The request fits within the assumed context window, provided the model's separate input and output limits are also satisfied.

What happens if the input is too large?

Depending on the model and application:

- The request may be rejected.
- Some content may be truncated.
- The application may need to split or summarize the document.

Application design principle

Do not send unnecessary information to the LLM.

More context is not automatically better. Relevant, well-organized context is often more useful than a large amount of unrelated information.

---

5. Embeddings

What is an embedding?

An embedding is a numerical vector representing a token or other piece of data.

Example:

Token: "Python"

Illustrative embedding:
[0.21, -0.45, 0.78, 0.12, ...]

Why are embeddings necessary?

A token ID is only an identifier.

For example:

Python → 1234
Java   → 5678

The numerical difference between these IDs does not tell the model how the words are related.

Embeddings provide learned numerical representations that the transformer can process.

Token ID vs embedding

Token ID| Embedding
Integer| Numerical vector
Identifies a token| Represents a token numerically
Vocabulary index| Learned representation
Example: "1234"| Example: "[0.2, 0.5, -0.1]"

Important distinction

A token's initial embedding is not its final contextual meaning.

Transformer layers update its representation based on the surrounding context.

Example:

I deposited money in the bank.

I sat beside the river bank.

The transformer can develop different contextual representations of "bank" in these two sentences.

---

6. Positional information

What is positional information?

Positional information allows the model to distinguish where tokens occur in a sequence.

Why is it necessary?

Consider:

The dog chased the cat.

The cat chased the dog.

Both sentences contain nearly the same words, but their meanings are different.

The model needs information about token order to distinguish them.

How does it work?

Transformers use mechanisms such as positional embeddings or rotary positional embeddings (RoPE) to incorporate position information.

A simplified representation is:

Token Representation
        +
Position Information
        ↓
Position-Aware Representation

Different transformer architectures implement this differently.

Permanent mental model

Embeddings help represent what a token is, while positional mechanisms help represent where it occurs.

---

7. Self-attention

What is self-attention?

Self-attention is a mechanism that allows a token's representation to incorporate information from other tokens in the available sequence.

In a typical autoregressive LLM, a token can attend to itself and earlier tokens, but not future tokens.

Why is self-attention necessary?

Consider:

The animal was tired because it ran all day.

To interpret "it", the model needs to connect it with "the animal."

Attention helps the model learn relationships between tokens.

Query, Key and Value

Each token representation is transformed into three vectors:

- Query (Q)
- Key (K)
- Value (V)

Query

The query represents what information a token is looking for.

Key

The key represents information used to determine how relevant a token is to a query.

Value

The value contains the information that can be passed forward when attention is assigned to that token.

Simple metaphor: Library search

Component| Library metaphor
Query| The information I am looking for
Key| The label used to find a relevant book
Value| The information inside the book

How attention works

Token Representations
        ↓
Create Q, K and V
        ↓
Compare Queries with Keys
        ↓
Calculate Attention Scores
        ↓
Apply Causal Mask
        ↓
Normalize Scores with Softmax
        ↓
Weighted Combination of Values
        ↓
Updated Token Representations

Attention formula

[
\operatorname{Attention}(Q,K,V)

\operatorname{softmax}
\left(
\frac{QK^T}{\sqrt{d_k}}+M
\right)V
]

Where:

- (Q): Query matrix.
- (K): Key matrix.
- (V): Value matrix.
- (d_k): Key vector dimension.
- (M): Causal attention mask.

The mask prevents a token from attending to future positions in a causal language model.

What does attention actually do?

Attention calculates how strongly each available token should contribute to the current token's updated representation.

It does not simply select one word. It can combine information from multiple tokens.

Multi-head attention

A transformer can use multiple attention heads.

Different heads can learn different relationships, such as:

- Grammatical relationships.
- References between words.
- Relationships between nearby tokens.
- Relationships across longer distances.

These are possible learned behaviors, not fixed responsibilities assigned to individual heads.

Application relevance

Attention helps LLMs:

- Understand relationships in documents.
- Interpret user instructions.
- Connect information across a resume.
- Generate contextually relevant responses.

However, attention does not guarantee that the model will interpret every relationship correctly.

---

8. Transformer architecture

What is a transformer?

A transformer is a neural network architecture that uses attention and other neural network operations to process information.

Modern autoregressive LLMs commonly use decoder-only transformer architectures.

Main components

Input Representations
        ↓
┌──────────────────────────┐
│ Transformer Block        │
│                          │
│ Self-Attention           │
│ Feed-Forward Network     │
│ Normalization            │
│ Residual Connections     │
└──────────────────────────┘
        ↓
Repeat Across Many Layers
        ↓
Output Projection
        ↓
Next-Token Scores

The exact ordering of normalization and other operations depends on the architecture.

Self-attention

Combines information across token positions.

Feed-forward network

Processes each token's representation through learned nonlinear transformations.

Residual connections

Allow information to pass around sublayers through addition, helping train deep networks.

Normalization

Helps stabilize the numerical behavior of the network.

Transformer layers

An LLM contains multiple transformer blocks.

As representations pass through these blocks, the model can develop increasingly complex contextual features.

Training vs inference

Training| Inference
Model learns from data| Model generates predictions
Parameters are updated| Parameters normally remain fixed
Uses optimization and backpropagation| Uses forward computation
Can require substantial compute| Runs when users make requests

Important: Sending a prompt to an LLM does not normally retrain the model.

---

9. Logits

What are logits?

Logits are the raw numerical scores produced by the model for possible next tokens.

Example:

Input:
Python is a programming

Illustrative output scores:

Candidate token| Logit
language| 8.2
tool| 4.1
system| 2.5
food| -1.0

The model produces scores for tokens in its vocabulary, not just the few shown here.

Are logits probabilities?

No.

Logits:

- Can be positive or negative.
- Do not have to be between 0 and 1.
- Do not have to sum to 1.

A softmax operation can convert logits into a probability distribution.

---

10. Softmax

What is softmax?

Softmax converts a collection of numerical scores into probabilities.

[
P_i=\frac{e^{z_i}}{\sum_j e^{z_j}}
]

Where (z_i) is the logit for a candidate token.

Example

Illustrative probability distribution:

Candidate token| Probability
language| 80%
tool| 15%
system| 4%
Other tokens| 1%

These probabilities sum to 100%.

Why is softmax necessary?

It allows the generation system to select a token based on a probability distribution.

Logits
   ↓
Softmax
   ↓
Probabilities
   ↓
Token Selection

---

11. Autoregressive text generation

What does autoregressive mean?

The model generates a token, adds it to the available sequence, and uses that updated sequence to predict the next token.

Example

Initial input:

Python is a

Step 1:

Python is a programming

Step 2:

Python is a programming language

Step 3:

Python is a programming language.

The model continues until a stopping condition is reached.

Generation loop

Receive Input
    ↓
Predict Next-Token Distribution
    ↓
Select a Token
    ↓
Append Token to Sequence
    ↓
Stopping Condition?
    ├── No → Predict Next Token
    └── Yes → Return Response

Why can generation be slow?

Generating a long response requires many sequential token-generation steps.

Applications can reduce perceived waiting time through streaming, which displays generated text as it becomes available.

Stopping conditions

Generation may stop when:

- An end-of-sequence token is generated.
- The maximum output token limit is reached.
- A configured stop sequence is encountered.
- The application or user cancels generation.

---

12. Temperature and sampling

What is sampling?

Sampling is a method of selecting the next token from a probability distribution.

The highest-probability token does not always have to be selected.

Temperature

Temperature changes how concentrated or spread out the probability distribution is before sampling.

[
P_i=\frac{e^{z_i/T}}{\sum_j e^{z_j/T}}
]

Where:

- (z_i) is the token's logit.
- (T) is the temperature, for (T>0).

Temperature| General behavior
Lower| More concentrated distribution
Higher| More varied token selection

Some APIs support a temperature setting of zero as a special case for near-deterministic or greedy decoding.

Example

Original probability distribution:

language: 70%
tool:     20%
system:   10%

Lower temperature generally increases the relative probability of the most likely token.

Higher temperature generally makes alternative tokens more likely.

Top-k sampling

Top-k sampling restricts selection to the k highest-probability tokens.

Example:

Top-k = 3

Only the three highest-ranked tokens remain eligible for sampling.

Top-p sampling

Top-p sampling selects from the smallest set of highest-probability tokens whose cumulative probability reaches the specified threshold.

Example:

Top-p = 0.90

The eligible token set must cover at least 90% of the probability mass before renormalization.

Comparison

Technique| What it controls
Temperature| Concentration of the probability distribution
Top-k| Maximum number of eligible tokens
Top-p| Cumulative probability of eligible tokens

Application decisions

For structured extraction tasks, lower temperature may help reduce variation.

For creative writing, higher temperature may provide more variety.

Not all models expose these settings, and low temperature does not guarantee factual correctness.

---

13. Hallucinations and incorrect outputs

What is a hallucination?

A hallucination occurs when an LLM generates unsupported or fabricated information as though it were true.

Example:

Question:
What is the candidate's Python experience?

Resume:
Python Developer: January 2023 – December 2024

LLM response:
The candidate has four years of Python experience.

The correct answer is two years.

Why might this happen?

- Incorrect data extraction.
- Missing information.
- Ambiguous instructions.
- Confusion between different roles.
- Incorrect model reasoning.
- Unsupported assumptions.

Important engineering principle

An incorrect LLM response does not automatically mean the model is the only problem.

The error may occur anywhere in the application pipeline.

---

14. Debugging an LLM application

Example: AI Resume Analyzer

Original resume:

Java Developer:
January 2021 – December 2022

Python Developer:
January 2023 – December 2024

Skills:
SQL, Docker

User question:

How many years of Python experience does this candidate have?

Incorrect response:

Four years.

Investigation process

Original Resume
      ↓
Check Extracted Text
      ↓
Check Structured Data
      ↓
Check Prompt Sent to LLM
      ↓
Check Raw LLM Response
      ↓
Identify the Failing Stage
      ↓
Fix and Retest

Step 1: Check the original data

Verify that the source resume contains the correct dates and roles.

Step 2: Check extracted data

Verify that the extraction system has not combined Java and Python experience.

Expected structured data:

{
  "experience": [
    {
      "role": "Java Developer",
      "start": "2021-01",
      "end": "2022-12"
    },
    {
      "role": "Python Developer",
      "start": "2023-01",
      "end": "2024-12"
    }
  ]
}

Step 3: Check the prompt

Verify that the LLM receives:

- The correct resume data.
- The correct user question.
- Clear instructions to count only Python experience.

Step 4: Check the raw model response

Determine whether the model itself generated the incorrect answer or whether another application component changed the response.

Step 5: Fix the failing stage

Possible improvements:

- Correct the extraction logic.
- Improve the prompt.
- Validate the model's output.
- Use deterministic Python code for date calculations.

Step 6: Test again

Test with multiple resumes containing:

- One programming language.
- Multiple programming languages.
- Overlapping employment dates.
- Missing dates.
- Different date formats.

Engineering lesson: Debug the complete pipeline before changing the model.

---

15. Practical Python experiment

Simulating next-token selection

import random


def select_next_token():
    tokens = ["language", "tool", "system"]
    probabilities = [0.70, 0.20, 0.10]

    return random.choices(
        tokens,
        weights=probabilities,
        k=1
    )[0]


def main():
    for _ in range(10):
        print(select_next_token())


if __name__ == "__main__":
    main()

What this experiment demonstrates

- A probability distribution can contain multiple possible outputs.
- Higher-probability tokens are generally selected more often.
- Sampling can produce different results across runs.

This is a simplified simulation, not a real transformer or LLM.

Simulating context window management

def check_context_window(
    input_tokens,
    output_tokens,
    context_limit
):
    total_tokens = input_tokens + output_tokens

    if total_tokens <= context_limit:
        return "Request fits"

    return "Context limit exceeded"


result = check_context_window(
    input_tokens=9000,
    output_tokens=2000,
    context_limit=16000
)

print(result)

Expected output:

Request fits

Application relevance

This function illustrates how an application can check a token budget before making an LLM request.

A production implementation must also account for the model's actual tokenizer, message formatting and separate input/output limits.

---

16. Connecting Day 3 concepts to real applications

Concept| Application engineering use
Tokenization| Estimate input size and API cost
Token IDs| Understand model input representation
Context window| Manage documents and conversation history
Embeddings| Understand numerical text representations
Positional information| Understand sequence order
Attention| Understand contextual relationships
Transformer blocks| Understand model processing
Logits| Understand next-token scoring
Softmax| Understand token probabilities
Sampling| Control output variability
Autoregressive generation| Understand latency and streaming
Output validation| Detect incorrect or malformed responses

---

17. Common mistakes

Mistake 1: Thinking one word always equals one token

Correction: A word may contain multiple tokens.

Mistake 2: Thinking token IDs represent meaning directly

Correction: Token IDs are vocabulary identifiers. Embeddings provide learned numerical representations.

Mistake 3: Thinking attention guarantees understanding

Correction: Attention helps the model use context but does not guarantee correct answers.

Mistake 4: Thinking logits are probabilities

Correction: Logits are raw scores. Softmax converts scores into probabilities.

Mistake 5: Thinking an LLM generates the entire answer at once

Correction: An autoregressive LLM generates tokens sequentially.

Mistake 6: Thinking temperature controls factual accuracy

Correction: Temperature controls the sampling distribution, not factual truth.

Mistake 7: Thinking a larger context window solves every problem

Correction: Relevant context, clear instructions and good data processing are still necessary.

Mistake 8: Blaming the model for every incorrect answer

Correction: Check the original data, extraction, prompt, model response and application logic.

---

18. Day 3 quick revision

Tokenization → Break text into tokens.

Token IDs → Identify tokens numerically.

Embeddings → Represent tokens as vectors.

Position → Represent token order.

Attention → Combine relevant contextual information.

Transformer blocks → Process token representations.

Logits → Raw next-token scores.

Softmax → Convert scores into probabilities.

Sampling → Select a next token.

Autoregressive generation → Repeat the process.

Validation → Check whether the output is correct.

