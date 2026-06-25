from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_ai_insight(data_summary: str, question: str) -> str:
    prompt = f"""
You are a senior e-commerce data analyst.
Here is the data summary:
{data_summary}

Business Question: {question}

Give:
1. Root cause analysis (2-3 sentences)
2. Three specific, actionable recommendations
Be concise and data-driven.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
