from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
def call_ai(
    prompt: str
) -> str:
    """
    Send a prompt to OpenAI and return the generated text.
    """
    try:
        response = client.chat.completions.create(
            model=os.getenv(
                "OPENAI_MODEL",
                "gpt-4.1-mini"
            ),
            temperature=0.3,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a precise resume-writing and "
                        "ATS optimisation assistant."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError(
                "OpenAI returned an empty response."
            )

        return content.strip()

    except Exception as exc:
        raise RuntimeError(
            f"AI generation failed: {str(exc)}"
        ) from exc