from pydantic import BaseModel


class ResumeScoreRequest(BaseModel):
    resume_text: str