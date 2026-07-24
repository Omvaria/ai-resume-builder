import re
from typing import Any


STOP_WORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "been",
    "being",
    "but",
    "by",
    "for",
    "from",
    "had",
    "has",
    "have",
    "he",
    "her",
    "hers",
    "him",
    "his",
    "i",
    "in",
    "is",
    "it",
    "its",
    "of",
    "on",
    "or",
    "our",
    "ours",
    "she",
    "that",
    "the",
    "their",
    "theirs",
    "them",
    "they",
    "this",
    "to",
    "was",
    "we",
    "were",
    "will",
    "with",
    "you",
    "your",
    "yours",
    "job",
    "role",
    "candidate",
    "required",
    "preferred",
    "responsibilities",
    "requirements"
}


def extract_keywords(text: str) -> set[str]:
    """
    Extract useful keywords from resume or job-description text.
    Common stop words and one-character words are excluded.
    """

    if not text:
        return set()

    words = re.findall(
        r"\b[a-zA-Z][a-zA-Z0-9+#.\-]*\b",
        text.lower()
    )

    keywords = {
        word.strip(".-")
        for word in words
        if len(word.strip(".-")) > 1
        and word.strip(".-") not in STOP_WORDS
    }

    return keywords


def calculate_ats_score(
    resume_text: str,
    job_description: str
) -> dict[str, Any]:
    """
    Compare resume keywords against job-description keywords.

    Returns:
        match_score
        matched_keywords
        missing_keywords
        resume_keyword_count
        job_keyword_count
    """

    resume_text = str(resume_text or "").strip()
    job_description = str(job_description or "").strip()

    if not resume_text:
        return {
            "match_score": 0,
            "matched_keywords": [],
            "missing_keywords": [],
            "resume_keyword_count": 0,
            "job_keyword_count": 0,
            "message": "Resume text is empty."
        }

    if not job_description:
        return {
            "match_score": 0,
            "matched_keywords": [],
            "missing_keywords": [],
            "resume_keyword_count": 0,
            "job_keyword_count": 0,
            "message": "Job description is empty."
        }

    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_description)

    matched_keywords = resume_keywords.intersection(
        job_keywords
    )

    missing_keywords = job_keywords.difference(
        resume_keywords
    )

    if not job_keywords:
        match_score = 0
    else:
        match_score = round(
            (
                len(matched_keywords)
                / len(job_keywords)
            )
            * 100,
            2
        )

    return {
        "match_score": match_score,
        "matched_keywords": sorted(
            matched_keywords
        ),
        "missing_keywords": sorted(
            missing_keywords
        ),
        "resume_keyword_count": len(
            resume_keywords
        ),
        "job_keyword_count": len(
            job_keywords
        ),
        "message": "ATS analysis completed successfully."
    }