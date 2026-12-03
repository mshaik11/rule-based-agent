# Rule-Based Multi-LLM AI Agent

## Project Overview

A Python-based Rule-Based AI Agent that integrates OpenAI and Google Gemini to generate responses, compare their performance, and evaluate the results.

The application accepts a user query, sends it to both Large Language Models (LLMs), measures their performance, and identifies which model performs better based on response time and token usage.

It also implements exception handling and fallback mechanisms to ensure the application continues working when an individual API provider fails.

## Technologies Used

- Python 3
- OpenAI API
- Google Gemini API
- Python-dotenv
- Rule-Based Processing
- Exception Handling
- Git and GitHub

## Project Architecture

```text
User Query
    |
    v
Rule-Based Processing
    |
    v
AI Agent
    |
    +-------------------+
    |                   |
    v                   v
OpenAI API          Gemini API
    |                   |
    v                   v
OpenAI Response     Gemini Response
    |                   |
    +---------+---------+
              |
              v
      Response Comparison
              |
              v
       Performance Evaluation
              |
              v
         Final Results
```

## Key Features

### 1. Rule-Based Query Processing
- Normalizes user input.
- Identifies greetings and other supported query patterns.
- Applies predefined rules before processing queries.

### 2. Multiple LLM Integration
- Integrates OpenAI API.
- Integrates Google Gemini API.
- Collects responses from both providers.

### 3. Performance Comparison
Compares:
- API response time.
- Token consumption.
- Response length.
- Faster model.
- Lower token usage.

### 4. Final Evaluation
Evaluates the performance comparison and identifies the winner for speed and token efficiency.

### 5. Error Handling and Fallback
- Handles OpenAI API failures independently.
- Handles Gemini API failures independently.
- Uses the available model response when the other provider fails.
- Handles scenarios where both APIs fail.
- Prevents the application from crashing due to handled API exceptions.

### 6. Input Validation
Rejects empty user queries.

## Project Structure

```text
rule-based-agent/
│
├── app/
│   ├── __init__.py
│   ├── rules.py
│   ├── schemas.py
│   ├── agent.py
│   ├── openai_client.py
│   ├── gemini_client.py
│   ├── comparison.py
│   ├── evaluator.py
│   └── main.py
│
├── test_openai.py
├── test_gemini.py
├── test_openai_config.py
├── test_rules.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/rule-based-agent.git
cd rule-based-agent
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 3: Activate the environment

macOS/Linux:

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API credentials

Create a local `.env` file and configure your OpenAI and Gemini API keys using the environment variable names expected by the respective client modules.

Never commit your `.env` file or expose API credentials publicly.

### Step 6: Run the application

```bash
python -m app.main
```

Enter a question when prompted.

## Testing and Validation

The application was manually tested against the following scenarios:

| Test Scenario | Expected Behavior |
|---|---|
| Both APIs working | Both responses and performance comparison generated |
| OpenAI API failure | Gemini response remains available |
| Gemini API failure | OpenAI response remains available |
| Both APIs failing | Meaningful error messages displayed without application crash |
| Empty user input | Input validation message displayed |

## Example Performance Metrics

The application measures and displays:

- OpenAI response time
- Gemini response time
- OpenAI token usage
- Gemini token usage
- OpenAI answer length
- Gemini answer length
- Faster model
- Lower token usage

Performance measurements depend on the query, model, API conditions, and execution environment.

## Learning Outcomes

- Python modular programming
- REST API integration
- Multi-LLM architecture
- Environment variable management
- Exception handling
- Fallback mechanisms
- Performance monitoring
- Token usage analysis
- Basic software testing

## Future Enhancements

- Add automated unit and integration tests.
- Implement concurrent API execution.
- Introduce advanced LLM evaluation metrics.
- Add logging and monitoring.
- Build a web interface.
- Integrate additional LLM providers.

## Author
Sameer Shaik

GitHub: https://github.com/mshaik11

Developed as a hands-on project exploring multi-LLM integration, rule-based processing, performance comparison, and reliable AI application design.
