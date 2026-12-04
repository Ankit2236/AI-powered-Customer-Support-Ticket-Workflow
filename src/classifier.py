
import os
import json
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0,
    timeout=30,
    max_retries=0
)


def classify_ticket(message: str):

    prompt = f"""
    You are an expert customer support ticket classifier.

    Analyze the following customer message.

    Classify it into:

    Category:
    - Billing
    - Technical
    - Account
    - Security
    - Feedback
    - Other

    Priority:
    - Low
    - Medium
    - High
    - Critical

    Intent:
    - Complaint
    - Question
    - Request
    - Feedback

    Return ONLY valid JSON in this format:

    {{
        "category": "Billing",
        "priority": "High",
        "intent": "Complaint"
    }}

    Customer message:
    {message}
    """

    response = llm.invoke(prompt)

    result = json.loads(response.text)

    return result
