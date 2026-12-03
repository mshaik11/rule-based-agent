
import os
import time

from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)


def get_gemini_response(query: str) -> dict:

    start_time = time.perf_counter()

    response = client.models.generate_content(
        model=MODEL,
        contents=query
    )

    end_time = time.perf_counter()

    answer = response.text or ""
    usage = response.usage_metadata

    return {
        "provider": "Gemini",
        "model": MODEL,
        "answer": answer,
        "response_time": round(end_time - start_time, 3),
        "input_tokens": usage.prompt_token_count if usage else None,
        "output_tokens": usage.candidates_token_count if usage else None,
        "total_tokens": usage.total_token_count if usage else None
    }
