def estimate_tokens(text):
    """
    Rough token estimate.

    This is only an approximation.
    Actual token counts depend on the model's tokenizer.
    """
    word_count = len(text.split())
    character_count = len(text)

    estimated_tokens = max(1, character_count // 4)

    return {
        "characters": character_count,
        "words": word_count,
        "estimated_tokens": estimated_tokens
    }


def main():
    text = input("Enter your text: ")

    if not text.strip():
        print("Error: Text cannot be empty.")
        return

    result = estimate_tokens(text)

    print("\nText Analysis")
    print("--------------------")
    print("Characters:", result["characters"])
    print("Words:", result["words"])
    print("Estimated tokens:", result["estimated_tokens"])

    print("\nNote: This is not an exact tokenizer count.")


if __name__ == "__main__":
    main()
