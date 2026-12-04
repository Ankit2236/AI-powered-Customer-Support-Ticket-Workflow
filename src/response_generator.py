
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0,
    timeout=30,
    max_retries=0
)


def generate_response(message: str, knowledge: list[str]):

    context = "\n\n".join(knowledge)

    prompt = f"""
You are a professional customer support assistant.

Customer Message:
{message}

Relevant Knowledge:
{context}

Instructions:
1. Write a polite and professional response.
2. Use the provided knowledge to answer.
3. Do not invent policies or information.
4. If information is insufficient, say that the support team will investigate.
5. Keep the response clear and easy to understand.

Generate the customer response:
"""

    response = llm.invoke(prompt)

    return response.text
