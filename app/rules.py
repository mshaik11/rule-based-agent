
import re


# Rule 1: Normalize user input
def normalize_query(query: str) -> str:
    """
    Remove unnecessary spaces and prepare
    the query for rule processing.
    """
    return re.sub(r"\s+", " ", query).strip()


# Rule 2: Identify greetings
def is_greeting(query: str) -> bool:
    greetings = [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "how are you"
    ]

    return query.lower().strip("!?.,") in greetings


# Rule 3: Identify query categories
def classify_query(query: str) -> str:

    query_lower = query.lower()

    rules = {
        "programming": [
            "python", "java", "javascript", "programming",
            "coding", "function", "algorithm", "api"
        ],

        "artificial_intelligence": [
            "artificial intelligence", "machine learning",
            "deep learning", "neural network", "llm",
            "generative ai", "chatgpt", "gemini"
        ],

        "database": [
            "sql", "mysql", "database", "postgresql",
            "mongodb", "query"
        ],

        "cloud_computing": [
            "cloud computing", "aws", "azure",
            "google cloud", "cloud infrastructure"
        ],

        "cybersecurity": [
            "cybersecurity", "cyber security", "hacking",
            "firewall", "encryption", "vulnerability",
            "penetration testing", "siem"
        ]
    }

    for category, keywords in rules.items():
        if any(keyword in query_lower for keyword in keywords):
            return category

    return "general"



# Rule 4: Process user query
def process_query(query: str) -> dict:

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    cleaned_query = normalize_query(query)
    query_lower = cleaned_query.lower().strip("!?., ")

    # Rule 4.1: Greeting
    if is_greeting(cleaned_query):
        return {
            "query": cleaned_query,
            "category": "greeting",
            "action": "predefined_response",
            "rule": "greeting_rule",
            "response": "Hello! How can I help you today?",
            "compare_llms": False
        }

    # Rule 4.2: Identity
    if query_lower in ["who are you", "what are you"]:
        return {
            "query": cleaned_query,
            "category": "identity",
            "action": "predefined_response",
            "rule": "identity_rule",
            "response": "I am an AI agent powered by ChatGPT and Gemini.",
            "compare_llms": False
        }

    # Rule 4.3: Farewell
    if query_lower in ["bye", "goodbye", "see you"]:
        return {
            "query": cleaned_query,
            "category": "farewell",
            "action": "predefined_response",
            "rule": "farewell_rule",
            "response": "Goodbye! Have a great day.",
            "compare_llms": False
        }

    # Rule 4.4: Classify other queries
    category = classify_query(cleaned_query)

    return {
        "query": cleaned_query,
        "category": category,
        "action": "compare_both_llms",
        "rule": "llm_comparison_rule",
        "compare_llms": True
    }
