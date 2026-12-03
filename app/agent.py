
from app.openai_client import get_openai_response
from app.gemini_client import get_gemini_response
from app.comparison import compare_responses
from app.evaluator import evaluate_responses


def run_agent(query: str):

    # Step 1: Get OpenAI response independently
    try:
        openai_result = get_openai_response(query)
    except Exception as e:
        openai_result = {
            "error": str(e)
        }

    # Step 2: Get Gemini response independently
    try:
       gemini_result = get_gemini_response(query)
    except Exception as e:
        gemini_result = {
            "error": str(e)
        }

    # Step 3: Compare only if both APIs succeeded
    if "error" not in openai_result and "error" not in gemini_result:

        comparison = compare_responses(
            openai_result,
            gemini_result
        )

        evaluation = evaluate_responses(comparison)

    else:
        comparison = {
            "status": "Comparison unavailable",
            "reason": "Both APIs must succeed to compare responses."
        }

        evaluation = {
            "status": "Evaluation unavailable"
        }

    # Step 4: Collect everything
    results = {
        "query": query,
        "openai": openai_result,
        "gemini": gemini_result,
        "comparison": comparison,
        "evaluation": evaluation
    }

    return results
