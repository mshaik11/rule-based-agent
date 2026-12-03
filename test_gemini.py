from app.gemini_client import get_gemini_response

result = get_gemini_response(
    "Explain machine learning in simple words"
)

print(result)
