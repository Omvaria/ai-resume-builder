from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
# Adjust these imports if your schema or service function names are slightly different
from app.schemas.resume_schema import ImproveResumeRequest
from app.services.ai_resume_service import improve_resume_text

router = APIRouter(
    prefix="/ai",
    tags=["AI Processing"]
)

from fastapi import APIRouter, HTTPException

from app.schemas.resume_schema import ImproveResumeRequest

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/improve-resume")
def improve_resume(request: ImproveResumeRequest):
    try:
        content_to_improve = (
            request.current_content
            or request.resume_text
            or ""
        ).strip()

        if not content_to_improve and not request.resume_data:
            raise HTTPException(
                status_code=400,
                detail="Resume content is required"
            )

        return {
            "message": "Resume improvement request received",
            "section": request.section,
            "content": content_to_improve,
            "resume_data": request.resume_data,
            "job_description": request.job_description,
            "industry": request.industry,
            "job_title": request.job_title,
            "skills": request.skills
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not improve resume: {str(error)}"
        )