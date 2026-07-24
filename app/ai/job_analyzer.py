# app/ai/job_analyzer.py

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def analyze_job_description(job_description):

    prompt = f"""
    Analyze this job description.

    Return:
    1. Job Role
    2. Industry
    3. Key Skills
    4. ATS Keywords

    Job Description:

    {job_description}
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