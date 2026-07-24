from pydantic import BaseModel


class ResumeAnalysisRequest(BaseModel):
    section_id: int


class ATSRequest(BaseModel):
    resume_text: str
    job_description: str