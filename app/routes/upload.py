from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from docx import Document
from io import BytesIO

from app.database import get_db
from app.models.resume import Resume
from app.models.resume_section import ResumeSection
from app.models.user import User
from app.utils.dependencies import get_current_user

router = APIRouter(
    prefix="/upload",
    tags=["Upload Resume"]
)


@router.post("/docx")
async def upload_docx_resume(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="File name missing.")

    if not file.filename.lower().endswith(".docx"):
        raise HTTPException(
            status_code=400,
            detail="Only .docx files are allowed."
        )

    try:
        contents = await file.read()
        document = Document(BytesIO(contents))

        paragraphs = []

        for paragraph in document.paragraphs:
            text = paragraph.text.strip()
            if text:
                paragraphs.append(text)

        if not paragraphs:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this Word file."
            )

        full_text = "\n".join(paragraphs)

        resume = Resume(
            title=file.filename.replace(".docx", ""),
            industry="Uploaded Resume",
            user_id=current_user.id
        )

        db.add(resume)
        db.commit()
        db.refresh(resume)

        section = ResumeSection(
            resume_id=resume.id,
            section_type="uploaded_resume",
            content=full_text
        )

        db.add(section)
        db.commit()
        db.refresh(section)

        return {
            "message": "Resume uploaded successfully",
            "resume_id": resume.id,
            "filename": file.filename,
            "content": full_text
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Error uploading file: {str(error)}"
        )