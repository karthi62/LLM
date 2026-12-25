def get_score(dimension):
    while True:
        try:
            score = int(input(f"Score for {dimension} (1-5): "))

            if 1 <= score <= 5:
                return score

            print("Enter a score between 1 and 5.")

        except ValueError:
            print("Please enter a valid number.")


def evaluate_answer():
    print("LLM Answer Quality Evaluation")
    print("------------------------------")

    relevance = get_score("Relevance")
    evidence = get_score("Evidence")
    completeness = get_score("Completeness")
    format_score = get_score("Format")

    scores = {
        "Relevance": relevance,
        "Evidence": evidence,
        "Completeness": completeness,
        "Format": format_score
    }

    total_score = sum(scores.values())
    maximum_score = 20

    print("\nEvaluation Results")
    print("------------------------------")

    for dimension, score in scores.items():
        print(f"{dimension}: {score}/5")

    print(f"\nTotal Score: {total_score}/{maximum_score}")

    if total_score >= 17 and evidence >= 3:
        print("Result: Good quality. Ready for further review.")
    elif total_score >= 12:
        print("Result: Needs improvement.")
    else:
        print("Result: Poor quality. Review the answer.")

    if evidence < 3:
        print("Warning: Evidence score is too low. Verify important claims.")


if __name__ == "__main__":
    evaluate_answer()
