from typing import List


def compare_skills(resume_text: str, job_description: str):

    skills = [
        "Python",
        "Java",
        "C++",
        "SQL",
        "React",
        "Vue",
        "FastAPI",
        "AWS",
        "Docker",
        "Git",
        "Kubernetes",
        "Machine Learning",
        "TensorFlow",
        "PyTorch",
        "Power BI",
        "Excel"
    ]

    matched = []
    missing = []

    resume_lower = resume_text.lower()
    job_lower = job_description.lower()

    for skill in skills:

        if skill.lower() in job_lower:

            if skill.lower() in resume_lower:
                matched.append(skill)
            else:
                missing.append(skill)

    return {
        "matched_skills": matched,
        "missing_skills": missing
    }