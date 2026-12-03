from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Read OpenAI configuration
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL")

# Display configuration status
print("API Key loaded:", bool(api_key))
print("Model:", model)

