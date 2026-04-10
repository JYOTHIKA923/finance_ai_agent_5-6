import requests

def get_advice(total, category_sum):
    try:
        prompt = f"""
You are a professional and friendly financial advisor.

Analyze the user's spending and give advice in the EXACT format below.

User Data:
Total Spending: ₹{total}
Category Breakdown:
{category_sum}

Respond STRICTLY in this format:

1. Start with a friendly introduction (2-3 lines)

2. Explain overall spending (whether high/low)

3. Category-wise Insights:
- Mention each category and give advice

4. Practical Tips:
- Give at least 4-5 actionable tips

5. End with a motivating closing line

Important:
- Keep language simple
- Be practical and realistic
- Use ₹ currency
- Make it sound like human advice (not robotic)
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return f"AI Error: {str(e)}"