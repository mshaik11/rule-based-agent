
from app.rules import process_query


test_queries = [
    "Hello",
    "What is Python?",
    "Explain machine learning",
    "How does MySQL work?",
    "Explain AWS cloud computing",
    "What is cybersecurity?",
    "Tell me about technology"
]


for query in test_queries:

    result = process_query(query)

    print("\nUser Query:", query)
    print("Category:", result["category"])
    print("Action:", result["action"])
    print("Rule:", result["rule"])
    print("Compare LLMs:", result["compare_llms"])
    print("-" * 50)
