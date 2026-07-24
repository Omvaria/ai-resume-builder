from app.ai.ai_service import call_ai
import json


def analyze_resume_text(resume_text: str):
    prompt = f"""
Analyze this resume text.

Return ONLY valid JSON in this exact format:
{{
  "ats_score": 0,
  "strengths": [],
  "weaknesses": [],
  "suggestions": []
}}

Resume:
{resume_text}
"""

    result = call_ai(prompt)
    
    content = result or ""
    try:
        return json.loads(content)
    except Exception:
        return {
            "ats_score": 0,
            "strengths": [],
            "weaknesses": [],
            "suggestions": [result]
        }
        
from app.ai.ai_service import call_ai


def generate_professional_summary(field: str, department: str):
    prompt = f"""
    Create a professional resume summary for a user.

    Field: {field}
    Department: {department}

    Requirements:
    - 3 to 4 lines only
    - ATS-friendly
    - Professional tone
    - Suitable for a fresher or junior candidate
    - Do not use fake company names
    - Do not use placeholders
    """

    return call_ai(prompt)