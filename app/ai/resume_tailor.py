import json
import os
import re
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = (
    OpenAI(api_key=OPENAI_API_KEY)
    if OPENAI_API_KEY
    else None
)


def clean_json_response(content: str) -> str:
    cleaned = str(content or "").strip()

    cleaned = re.sub(
        r"^```json\s*",
        "",
        cleaned,
        flags=re.IGNORECASE
    )

    cleaned = re.sub(
        r"^```\s*",
        "",
        cleaned
    )

    cleaned = re.sub(
        r"\s*```$",
        "",
        cleaned
    )

    return cleaned.strip()


def normalise_list(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []

    cleaned_items: list[str] = []
    seen: set[str] = set()

    for item in value:
        text = str(item or "").strip()

        if not text:
            continue

        key = text.lower()

        if key not in seen:
            cleaned_items.append(text)
            seen.add(key)

    return cleaned_items


def tailor_resume(
    resume_text: str,
    job_description: str
) -> dict[str, Any]:
    resume_text = str(
        resume_text or ""
    ).strip()

    job_description = str(
        job_description or ""
    ).strip()

    if not resume_text:
        raise ValueError(
            "Resume text is required."
        )

    if not job_description:
        raise ValueError(
            "Job description is required."
        )

    if client is None:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured."
        )

    prompt = f"""
You are an expert ATS resume writer.

Create a new tailored resume description based on the original resume and the
target job description.

Your goal is to close the gap between the resume and the job description while
remaining truthful.

Important rules:

1. Do not invent employment, education, certifications, projects, achievements
   or years of experience.
2. Do not state that the candidate already has a missing skill unless the
   original resume supports it.
3. You may include missing skills using truthful wording such as:
   - currently developing knowledge of
   - familiar with
   - foundational understanding of
   - actively learning
   - interested in applying
4. Rewrite the professional summary so it matches the target role.
5. Rewrite existing experience and project descriptions using stronger,
   job-relevant wording.
6. Add relevant keywords naturally.
7. Create a new skills section divided into:
   - demonstrated_skills
   - developing_skills
8. Produce a complete new tailored resume description in plain text.
9. Keep the output ATS-friendly and professional.
10. Return only valid JSON.

Return exactly this JSON structure:

{{
  "professional_summary": "",
  "tailored_description": "",
  "tailored_resume": "",
  "demonstrated_skills": [],
  "developing_skills": [],
  "matched_skills": [],
  "missing_skills": [],
  "recommended_keywords": [],
  "improvement_suggestions": []
}}

Definitions:

- professional_summary:
  A new professional summary targeted to the job.

- tailored_description:
  A concise rewritten description that fills the gaps truthfully.

- tailored_resume:
  A complete tailored plain-text resume version.

- demonstrated_skills:
  Skills supported by the original resume.

- developing_skills:
  Important missing skills presented as learning or development areas.

- matched_skills:
  Important requirements found in both texts.

- missing_skills:
  Important requirements missing from the original resume.

- recommended_keywords:
  Relevant ATS keywords that can be used truthfully.

ORIGINAL RESUME:
{resume_text}

TARGET JOB DESCRIPTION:
{job_description}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional resume tailoring assistant. "
                        "Return valid JSON only."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={
                "type": "json_object"
            },
            temperature=0.2
        )

    except Exception as error:
        print(
            "OpenAI tailoring request error:",
            repr(error)
        )

        raise RuntimeError(
            f"OpenAI tailoring request failed: {str(error)}"
        ) from error

    content = (
        response
        .choices[0]
        .message
        .content
        or ""
    ).strip()

    if not content:
        raise RuntimeError(
            "OpenAI returned an empty tailoring response."
        )

    cleaned_content = clean_json_response(
        content
    )

    try:
        parsed = json.loads(
            cleaned_content
        )

    except json.JSONDecodeError as error:
        print(
            "Invalid tailoring JSON:",
            cleaned_content
        )

        raise RuntimeError(
            "The AI returned invalid tailoring JSON."
        ) from error

    if not isinstance(parsed, dict):
        raise RuntimeError(
            "The AI tailoring response was not a JSON object."
        )

    result: dict[str, Any] = {
        "professional_summary": str(
            parsed.get(
                "professional_summary",
                ""
            )
            or ""
        ).strip(),

        "tailored_description": str(
            parsed.get(
                "tailored_description",
                ""
            )
            or ""
        ).strip(),

        "tailored_resume": str(
            parsed.get(
                "tailored_resume",
                ""
            )
            or ""
        ).strip(),

        "demonstrated_skills": normalise_list(
            parsed.get(
                "demonstrated_skills",
                []
            )
        ),

        "developing_skills": normalise_list(
            parsed.get(
                "developing_skills",
                []
            )
        ),

        "matched_skills": normalise_list(
            parsed.get(
                "matched_skills",
                []
            )
        ),

        "missing_skills": normalise_list(
            parsed.get(
                "missing_skills",
                []
            )
        ),

        "recommended_keywords": normalise_list(
            parsed.get(
                "recommended_keywords",
                []
            )
        ),

        "improvement_suggestions": normalise_list(
            parsed.get(
                "improvement_suggestions",
                []
            )
        )
    }

    return result