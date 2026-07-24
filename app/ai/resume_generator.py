from app.ai.ai_service import call_ai


def improve_resume_text(text: str):

    prompt = f"""
You are a professional resume writer.

Improve this resume content.

Rules:
- Make it professional
- ATS friendly
- Keep meaning same
- Use action verbs
- Keep concise

Resume text:

{text}

Return only improved text.
"""

    return call_ai(prompt)


def analyze_resume_text(text: str):

    word_count = len(text.split())

    character_count = len(text)

    if word_count < 30:
        recommendation = (
            "Section is too short. Add more details, achievements and skills."
        )

    elif word_count < 80:
        recommendation = (
            "Good content. Add quantified achievements for stronger impact."
        )

    else:
        recommendation = (
            "Strong section. Ensure keywords match target job description."
        )

    return {
        "word_count": word_count,
        "character_count": character_count,
        "recommendation": recommendation
    }