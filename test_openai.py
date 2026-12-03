
from app.openai_client import get_openai_response


query = "What is Artificial Intelligence? Explain with a simple example."

try:
    result = get_openai_response(query)

    print("\n========== OPENAI RESPONSE ==========")

    print("\nProvider:", result["provider"])
    print("Model:", result["model"])

    print("\nAnswer:")
    print(result["answer"])

    print("\n========== PERFORMANCE METRICS ==========")

    print("Response Time:", result["response_time"], "seconds")
    print("Input Tokens:", result["input_tokens"])
    print("Output Tokens:", result["output_tokens"])
    print("Total Tokens:", result["total_tokens"])

except Exception as error:
    print("OpenAI API Error:", error)

