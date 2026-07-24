from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

class ResumeSectionUpdate(BaseModel):
    section_type: Optional[str] = None
    title: Optional[str] = None
    content: Optional[str] = None
    position: Optional[int] = None
    section_data: Optional[Dict[str, Any]] = None

    model_config = ConfigDict(
        extra="ignore"
    )


class ResumeSectionResponse(BaseModel):
    id: int
    resume_id: int

    section_type: str

    title: Optional[str] = None
    content: Optional[str] = None

    position: Optional[int] = 0

    section_data: Dict[str, Any] = Field(
        default_factory=dict
    )

    model_config = ConfigDict(
        from_attributes=True
    )

# =========================================================
# SHARED VALIDATION MIXIN
# =========================================================

class SkillsValidatorMixin:
    @field_validator(
        "skills",
        mode="before",
        check_fields=False
    )
    @classmethod
    def normalize_skills(
        cls,
        value: Any
    ) -> str:
        if value is None:
            return ""

        if isinstance(value, list):
            return ", ".join(
                str(skill).strip()
                for skill in value
                if str(skill).strip()
            )

        return str(value).strip()


# =========================================================
# CREATE RESUME
# =========================================================

class ResumeCreate(
    SkillsValidatorMixin,
    BaseModel
):
    title: Optional[str] = None
    industry: Optional[str] = None

    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None

    summary: Optional[str] = None
    professional_summary: Optional[str] = None

    skills: Optional[str] = None
    photo: Optional[str] = None

    template_type: Optional[str] = "simple_ats"

    experiences: List[Any] = Field(
        default_factory=list
    )

    education: List[Any] = Field(
        default_factory=list
    )

    projects: List[Any] = Field(
        default_factory=list
    )

    certifications: List[Any] = Field(
        default_factory=list
    )

    experience_level: Optional[str] = None
    job_description: Optional[str] = None

    suggested_technical_skills: List[str] = Field(
        default_factory=list
    )

    suggested_soft_skills: List[str] = Field(
        default_factory=list
    )

    suggested_keywords: List[str] = Field(
        default_factory=list
    )

    model_config = ConfigDict(
        extra="ignore"
    )


# =========================================================
# SAVE / UPDATE RESUME
# =========================================================

class ResumeSaveRequest(
    SkillsValidatorMixin,
    BaseModel
):
    title: Optional[str] = None
    industry: Optional[str] = None

    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None

    summary: Optional[str] = None
    professional_summary: Optional[str] = None

    skills: Optional[str] = None
    photo: Optional[str] = None

    template_type: Optional[str] = None

    experiences: List[Any] = Field(
        default_factory=list
    )

    education: List[Any] = Field(
        default_factory=list
    )

    projects: List[Any] = Field(
        default_factory=list
    )

    certifications: List[Any] = Field(
        default_factory=list
    )

    experience_level: Optional[str] = None
    job_description: Optional[str] = None

    suggested_technical_skills: List[str] = Field(
        default_factory=list
    )

    suggested_soft_skills: List[str] = Field(
        default_factory=list
    )

    suggested_keywords: List[str] = Field(
        default_factory=list
    )

    model_config = ConfigDict(
        from_attributes=True,
        extra="ignore"
    )


# This alias prevents old routes that import ResumeUpdate
# from causing an ImportError.
class ResumeUpdate(ResumeSaveRequest):
    pass


# =========================================================
# SAVE ONLY REPEATING RESUME SECTIONS
# =========================================================

class ResumeSectionSave(BaseModel):
    experiences: List[Any] = Field(
        default_factory=list
    )

    education: List[Any] = Field(
        default_factory=list
    )

    projects: List[Any] = Field(
        default_factory=list
    )

    certifications: List[Any] = Field(
        default_factory=list
    )

    model_config = ConfigDict(
        extra="ignore"
    )


# =========================================================
# AI IMPROVE RESUME
# =========================================================

class ImproveResumeRequest(BaseModel):
    resume_text: str = Field(
        default="",
        description="Complete resume text that should be improved"
    )

    job_description: Optional[str] = Field(
        default=None,
        description="Optional job description used to tailor the resume"
    )

    section: Optional[str] = Field(
        default=None,
        description="Optional resume section to improve"
    )

    current_content: Optional[str] = Field(
        default=None,
        description="Current content of the selected resume section"
    )

    industry: Optional[str] = None
    job_title: Optional[str] = None

    skills: List[str] = Field(
        default_factory=list
    )

    resume_data: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Optional complete structured resume data"
    )

    model_config = ConfigDict(
        extra="ignore"
    )


# =========================================================
# GENERATE SUMMARY AND SKILLS
# =========================================================

class GenerateSummarySkillsRequest(BaseModel):
    job_title: str

    department: Optional[str] = None
    industry: Optional[str] = None

    experience_level: Optional[str] = "Entry Level"
    job_description: Optional[str] = None

    current_skills: List[str] = Field(
        default_factory=list
    )

    education: Optional[str] = None
    experience: Optional[str] = None

    model_config = ConfigDict(
        extra="ignore"
    )


class GenerateSummarySkillsResponse(BaseModel):
    professional_summary: str

    technical_skills: List[str] = Field(
        default_factory=list
    )

    soft_skills: List[str] = Field(
        default_factory=list
    )

    keywords: List[str] = Field(
        default_factory=list
    )


class ATSRequest(BaseModel):
    resume_text: str = Field(
        ...,
        min_length=1
    )

    job_description: str = Field(
        ...,
        min_length=1
    )