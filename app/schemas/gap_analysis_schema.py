from pydantic import BaseModel, Field


class GapAnalysisRequest(BaseModel):
    resume_text: str = Field(
        ...,
        min_length=1
    )

    job_description: str = Field(
        ...,
        min_length=1
    )