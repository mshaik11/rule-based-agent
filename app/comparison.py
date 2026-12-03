
def compare_responses(openai_result, gemini_result):

    comparison = {
        "openai_response_time": openai_result["response_time"],
        "gemini_response_time": gemini_result["response_time"],

        "openai_tokens": openai_result["total_tokens"],
        "gemini_tokens": gemini_result["total_tokens"],

        "openai_answer_length": len(openai_result["answer"]),
        "gemini_answer_length": len(gemini_result["answer"]),

        "faster_model": (
            "OpenAI"
            if openai_result["response_time"] < gemini_result["response_time"]
            else "Gemini"
        ),

        "lower_token_usage": (
            "OpenAI"
            if openai_result["total_tokens"] < gemini_result["total_tokens"]
            else "Gemini"
        )
    }

    return comparison
