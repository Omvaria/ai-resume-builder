import json
from typing import Any, Dict, List

from app.ai.ai_service import call_ai


def clean_string_list(
    value: Any,
    maximum_items: int = 15
) -> List[str]:
    """
    Convert an AI-returned value into a clean list of unique strings.
    """

    if not isinstance(value, list):
        return []

    cleaned_items: List[str] = []
    seen_items: set[str] = set()

    for item in value:
        skill = str(item or "").strip()

        if not skill:
            continue

        normalized_skill = skill.casefold()

        if normalized_skill in seen_items:
            continue

        seen_items.add(normalized_skill)
        cleaned_items.append(skill)

        if len(cleaned_items) >= maximum_items:
            break

    return cleaned_items


def parse_ai_json(ai_result: str) -> Dict[str, Any]:
    """
    Parse a JSON response even when the model adds Markdown code fences.
    """

    cleaned_result = str(ai_result or "").strip()

    if cleaned_result.startswith("```json"):
        cleaned_result = cleaned_result[7:]

    elif cleaned_result.startswith("```"):
        cleaned_result = cleaned_result[3:]

    if cleaned_result.endswith("```"):
        cleaned_result = cleaned_result[:-3]

    cleaned_result = cleaned_result.strip()

    try:
        parsed_result = json.loads(cleaned_result)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "The AI returned an invalid response format."
        ) from exc

    if not isinstance(parsed_result, dict):
        raise ValueError(
            "The AI response must be a JSON object."
        )

    return parsed_result


def generate_summary_and_skills(
    job_title: str,
    department: str | None = None,
    experience_level: str | None = None,
    job_description: str | None = None,
    current_skills: List[str] | None = None,
    education: str | None = None,
    experience: str | None = None
) -> Dict[str, Any]:
    """
    Generate an editable professional summary and recommended skills.
    """

    safe_current_skills = current_skills or []

    prompt = f"""
You are an expert resume writer and ATS optimisation assistant.

Create a professional resume summary and recommend important skills for
the target role.

Target job title:
{job_title}

Department:
{department or "Not provided"}

Experience level:
{experience_level or "Entry Level"}

Target job description:
{job_description or "No job description provided"}

Candidate's confirmed current skills:
{", ".join(safe_current_skills) if safe_current_skills else "None provided"}

Candidate's education:
{education or "Not provided"}

Candidate's experience:
{experience or "Not provided"}

Important requirements:

1. Write a professional summary of approximately 70 to 110 words.
2. Do not invent employment history, qualifications, achievements,
   certifications, years of experience, tools, or skills.
3. The summary may mention only skills already confirmed by the candidate.
4. Recommend technical skills commonly required for the target role.
5. Recommend relevant soft skills.
6. Extract useful ATS keywords from the target role and job description.
7. Do not duplicate skills.
8. Return only valid JSON.
9. Do not include Markdown or explanatory text.

Use exactly this JSON structure:

{{
    "professional_summary": "Generated summary",
    "technical_skills": [
        "Skill 1",
        "Skill 2"
    ],
    "soft_skills": [
        "Skill 1",
        "Skill 2"
    ],
    "keywords": [
        "Keyword 1",
        "Keyword 2"
    ]
}}
"""

    raw_result = call_ai(prompt)

    parsed_result = parse_ai_json(
        str(raw_result or "")
    )

    professional_summary = str(
        parsed_result.get(
            "professional_summary",
            ""
        )
        or ""
    ).strip()

    if not professional_summary:
        raise ValueError(
            "The AI did not generate a professional summary."
        )

    return {
        "professional_summary": professional_summary,
        "technical_skills": clean_string_list(
            parsed_result.get("technical_skills"),
            maximum_items=15
        ),
        "soft_skills": clean_string_list(
            parsed_result.get("soft_skills"),
            maximum_items=10
        ),
        "keywords": clean_string_list(
            parsed_result.get("keywords"),
            maximum_items=15
        )
    }