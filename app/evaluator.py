
def evaluate_responses(comparison):

    evaluation = {
        "speed_winner": comparison["faster_model"],
        "token_efficiency_winner": comparison["lower_token_usage"],

        "answer_length_comparison": (
            "OpenAI generated a longer answer"
            if comparison["openai_answer_length"] > comparison["gemini_answer_length"]
            else "Gemini generated a longer answer"
            if comparison["gemini_answer_length"] > comparison["openai_answer_length"]
            else "Both generated answers of equal length"
        )
    }

    return evaluation
