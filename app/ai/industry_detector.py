from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def detect_industry(
    job_description
):

    prompt = f"""
    Identify the industry.

    Possible industries:

    IT
    Finance
    Banking
    HR
    Marketing
    MBA
    Operations

    Job Description:

    {job_description}

    Return only industry name.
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

    return (
        response
        .choices[0]
        .message
        .content
    )