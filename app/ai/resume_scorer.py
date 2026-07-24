from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def score_resume(resume_text):

    prompt = f"""
    Analyze this resume.

    Return:
    1. Overall Score (0-100)
    2. Strengths
    3. Weaknesses
    4. Recommendations
    5. ATS Readiness

    Resume:

    {resume_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content