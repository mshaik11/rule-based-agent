
import os
import time

from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read API configuration
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

# Validate API key
if not API_KEY:
    raise ValueError("OpenAI API key not found in .env file")

# Initialize OpenAI client
client = OpenAI(api_key=API_KEY)


def get_openai_response(query: str) -> dict:
    """
    Send user query to ChatGPT and collect response metrics.
    """

    start_time = time.perf_counter()

    response = client.responses.create(
        model=MODEL,
        input=query
    )

    end_time = time.perf_counter()

    answer = response.output_text

    usage = response.usage

    return {
        "provider": "OpenAI",
        "model": MODEL,
        "answer": answer,
        "response_time": round(end_time - start_time, 3),
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens,
        "total_tokens": usage.total_tokens
    }

