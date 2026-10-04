import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
DEFAULT_MODEL_NAME = "qwen/qwen3.8-27b"
MODEL_NAME = os.getenv("MODEL_NAME", DEFAULT_MODEL_NAME).strip()
if MODEL_NAME == "llama-3.3-70b-versatile":
    MODEL_NAME = DEFAULT_MODEL_NAME

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


def ask_llm(prompt):
    if not client:
        return (
            "### Warranty Summary\n\n"
            "- The AI service is unavailable right now, but the dashboard has already analyzed the relevant warranty data.\n"
            "- Focus on the most common failure patterns, dealer exposure, and month-over-month trends for the fastest action.\n"
            "- Review the chart and compare top parts, categories, or dealer performance to prioritize follow-up work."
        )

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are an automotive warranty analytics assistant.
                    Provide concise and accurate business insights.
                    """
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"### Warranty Insight\n\n- The AI model encountered a temporary issue: {str(e)}\n- Please review the chart and the summarized data below to continue the analysis.\n- The underlying numbers still provide the key operational signal."