from app.agent import run_agent


def main():

    print("\n========== AI AGENT APPLICATION ==========")

    query = input("\nEnter your question: ").strip()

    # Validate user input
    if not query:
        print("\nError: Please enter a valid question.")
        return

    # Execute AI agent
    result = run_agent(query)

    # Display OpenAI response
    print("\n========== OPENAI RESPONSE ==========")

    openai_result = result["openai"]

    if "error" in openai_result:
        print("OpenAI API Failed:", openai_result["error"])
    else:
        print(openai_result.get("answer", "No answer returned."))

    # Display Gemini response
    print("\n========== GEMINI RESPONSE ==========")

    gemini_result = result["gemini"]

    if "error" in gemini_result:
        print("Gemini API Failed:", gemini_result["error"])
    else:
        print(gemini_result.get("answer", "No answer returned."))

    # Identify available response
    print("\n========== FINAL AI RESPONSE ==========")

    if "error" not in openai_result:
        print("Using OpenAI response:")
        print(openai_result.get("answer", "No answer returned."))

    elif "error" not in gemini_result:
        print("Using Gemini response:")
        print(gemini_result.get("answer", "No answer returned."))

    else:
        print("Both AI providers failed.")
        print("Please try again later.")

    # Display performance comparison
    print("\n========== PERFORMANCE COMPARISON ==========")

    comparison = result["comparison"]

    for key, value in comparison.items():
        print(f"{key}: {value}")

    # Display final evaluation
    print("\n========== FINAL EVALUATION ==========")

    evaluation = result["evaluation"]

    for key, value in evaluation.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()