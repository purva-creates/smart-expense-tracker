import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Health", "Other"]

def categorize_expense(description):
    prompt = f"""Classify this expense description into exactly one of these categories: {", ".join(CATEGORIES)}.
Description: "{description}"
Reply with ONLY the category name, nothing else."""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=10
        )
        category = response.choices[0].message.content.strip()
        if category in CATEGORIES:
            return category
        return "Other"
    except Exception as e:
        print(f"Categorization error: {e}")
        return "Other"