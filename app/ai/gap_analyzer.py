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
    """
    Remove Markdown code fences that may surround JSON.
    """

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


def normalise_string_list(
    value: Any
) -> list[str]:
    """
    Convert an AI-generated value into a clean list of strings.
    """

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


def analyze_gap(
    resume_text: str,
    job_description: str
) -> dict[str, Any]:
    """
    Compare a resume with a job description using OpenAI.
    """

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
You are an applicant tracking system and resume skill-gap analyst.

Compare the resume against the job description.

Analyse only meaningful job-related requirements, including:

- programming languages
- frameworks and libraries
- databases
- cloud platforms
- development tools
- methodologies
- qualifications
- domain knowledge
- important professional skills

Do not include generic filler words such as:
motivated, eager, success, new, strong, apply, committed,
candidate, team, environment, knowledge or development,
unless they represent a clear job requirement.

Return only valid JSON in exactly this structure:

{{
  "ats_score": 0,
  "matched_skills": [],
  "missing_skills": [],
  "strengths": [],
  "recommendations": [],
  "recommendation": ""
}}

Rules:

1. ats_score must be a number between 0 and 100.
2. matched_skills must contain requirements clearly supported by the resume.
3. missing_skills must contain important job requirements not demonstrated in the resume.
4. Do not claim that the candidate has a skill when the resume does not support it.
5. Keep each list item concise.
6. recommendation must be a concise summary.
7. Return JSON only, without Markdown.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You analyse resumes accurately "
                    "and return valid JSON only."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    content = (
        response
        .choices[0]
        .message
        .content
        or ""
    )

    cleaned_content = clean_json_response(
        content
    )

    try:
        parsed = json.loads(
            cleaned_content
        )
    except json.JSONDecodeError as error:
        raise RuntimeError(
            "The AI returned invalid JSON: "
            f"{cleaned_content}"
        ) from error

    raw_score = parsed.get(
        "ats_score",
        0
    )

    try:
        ats_score = float(
            raw_score
        )
    except (
        TypeError,
        ValueError
    ):
        ats_score = 0.0

    ats_score = max(
        0.0,
        min(100.0, ats_score)
    )

    return {
        "ats_score": round(
            ats_score,
            2
        ),
        "matched_skills":
            normalise_string_list(
                parsed.get(
                    "matched_skills"
                )
            ),
        "missing_skills":
            normalise_string_list(
                parsed.get(
                    "missing_skills"
                )
            ),
        "strengths":
            normalise_string_list(
                parsed.get(
                    "strengths"
                )
            ),
        "recommendations":
            normalise_string_list(
                parsed.get(
                    "recommendations"
                )
            ),
        "recommendation": str(
            parsed.get(
                "recommendation",
                ""
            )
            or ""
        ).strip()
    }