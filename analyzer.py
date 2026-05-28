import anthropic
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
def analyze_news(company_name, headlines):
    if not headlines:
        return {"error": "No headlines found for this company."}

    headlines_text = ""
    for i, h in enumerate(headlines, 1):
        headlines_text += f"{i}. {h['title']} ({h['source']}, {h['published']})\n"

    prompt = f"""You are a financial analyst. Analyze these recent news headlines about {company_name} and return a JSON object.

Headlines:
{headlines_text}

Return ONLY a JSON object with no markdown, no extra text, exactly this structure:
{{
    "sentiment_score": (integer from -100 to +100),
    "sentiment_label": ("Positive" or "Negative" or "Neutral"),
    "outlook": ("Bullish" or "Bearish" or "Neutral"),
    "summary": "2-3 sentences summarizing the overall market sentiment based on these headlines",
    "risks": ["risk 1", "risk 2", "risk 3"],
    "opportunities": ["opportunity 1", "opportunity 2", "opportunity 3"]
}}"""

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = message.content[0].text.strip()
    clean = raw.replace("```json", "").replace("```", "").strip()
    result = json.loads(clean)
    return result