from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.schemas.resume_schema import (GenerateSummarySkillsRequest, GenerateSummarySkillsResponse,ResumeCreate,ResumeSaveRequest,)
from app.database import get_db
from app.models.resume import Resume
from app.schemas.resume_schema import ( ResumeSectionUpdate, ResumeSectionResponse,)
from app.models.user import User
from app.utils.dependencies import get_current_user
from app.services.ats_service import calculate_ats_score
from app.schemas.analysis_schema import ATSRequest
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.ai.resume_generator import (improve_resume_text, analyze_resume_text)
from app.schemas.resume_schema import ResumeSaveRequest
from app.services.pdf_generator import generate_resume_pdf
from app.schemas.tailor_schema import TailorResumeRequest
from app.ai.resume_tailor import tailor_resume
from app.services.gap_analysis_service import compare_skills
from app.schemas.gap_analysis_schema import GapAnalysisRequest
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from io import BytesIO
from app.database import get_db
from app.models.resume import Resume
from app.models.resume_section import ResumeSection
from app.models.user import User
from app.services.pdf_generator import generate_resume_pdf
from fastapi import APIRouter, Depends, HTTPException, status
from app.ai.summary_skills_generator import ( generate_summary_and_skills)
from app.schemas.resume_schema import ( GenerateSummarySkillsRequest, GenerateSummarySkillsResponse)
from fastapi import HTTPException
from app.services.ats_service import calculate_ats_score
from app.ai.gap_analyzer import analyze_gap
from app.schemas.gap_analysis_schema import (GapAnalysisRequest)
import json
import os
router = APIRouter(prefix="", tags=["Resume"])

# =====================================================
# CREATE RESUME
# =====================================================

@router.post("/create")
def create_resume(
    request: ResumeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = Resume(
        title=request.title,
        industry=request.industry,
        user_id=current_user.id
    )

    db.add(resume)
    db.commit()
    db.refresh(resume)

    return {
        "message": "Resume created",
        "resume": resume
    }


# =====================================================
# GET ALL USER RESUMES
# =====================================================

@router.get("/all")
def get_all_resumes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resumes = (
        db.query(Resume)
        .filter(Resume.user_id == current_user.id)
        .all()
    )

    return [
        {
            "id": resume.id,
            "title": resume.title,
            "industry": resume.industry,
            "user_id": resume.user_id
        }
        for resume in resumes
    ]

# =====================================================
# UPDATE RESUME
# =====================================================

# app/routes/resume.py
@router.put("/{resume_id}")
def update_resume(
    resume_id: int,
    request: ResumeCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(Resume.id == resume_id, Resume.user_id == current_user.id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    # Update all fields
    resume.title = request.title #type:ignore
    resume.industry = request.industry #type:ignore
    resume.name = request.name
    resume.email = request.email
    resume.phone = request.phone
    resume.summary = request.summary

    db.commit()
    db.refresh(resume)
    return {"message": "Resume updated", "resume": resume}


# =====================================================
# ADD SECTION
# =====================================================

@router.post(
    "/{resume_id}/sections",
    response_model=ResumeSectionResponse
)
def add_section(
    resume_id: int,
    section_data: ResumeSectionUpdate,
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(Resume.id == resume_id)
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    new_section = ResumeSection(
        resume_id=resume_id,
        section_type=section_data.section_type,
        title=section_data.title,
        content=section_data.content,
        position=section_data.position,
        section_data=section_data.section_data
    )

    try:
        db.add(new_section)
        db.commit()
        db.refresh(new_section)

        return new_section

    except Exception as error:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Unable to add resume section: {str(error)}"
        )


# =====================================================
# UPDATE SECTION
# =====================================================

@router.put(
    "/update-section/{section_id}",
    response_model=ResumeSectionResponse
)
def update_section(
    section_id: int,
    request: ResumeSectionUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    section = (
        db.query(ResumeSection)
        .join(
            Resume,
            Resume.id == ResumeSection.resume_id
        )
        .filter(
            ResumeSection.id == section_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not section:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Section not found"
        )

    update_data = request.model_dump(
        exclude_unset=True
    )

    for field_name, value in update_data.items():
        if hasattr(section, field_name):
            setattr(
                section,
                field_name,
                value
            )

    try:
        db.commit()
        db.refresh(section)

        return section

    except Exception as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unable to update section: {str(error)}"
        ) from error


# =====================================================
# DELETE SECTION
# =====================================================

@router.delete("/delete-section/{section_id}")
def delete_section(
    section_id: int,
    db: Session = Depends(get_db)
):
    section = (
        db.query(ResumeSection)
        .filter(ResumeSection.id == section_id)
        .first()
    )

    if not section:
        raise HTTPException(
            status_code=404,
            detail="Section not found"
        )

    db.delete(section)
    db.commit()

    return {
        "message": "Section deleted"
    }


# =====================================================
# ANALYZE RESUME
# =====================================================

@router.get("/analysis/{resume_id}")
def analyze_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    sections = (
        db.query(ResumeSection)
        .filter(
            ResumeSection.resume_id == resume_id
        )
        .all()
    )

    full_text = ""

    for section in sections:
        full_text += f"{section.content}\n"

   

    return {
        "resume_text": full_text
    }
# =====================================================
# DASHBOARD STATS
# =====================================================

@router.get("/dashboard")
def dashboard(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resumes = (
        db.query(Resume)
        .filter(Resume.user_id == current_user.id)
        .all()
    )

    total_sections = (
        db.query(ResumeSection)
        .join(Resume, Resume.id == ResumeSection.resume_id)
        .filter(Resume.user_id == current_user.id)
        .count()
    )

    return {
        "user": current_user.username,
        "total_resumes": len(resumes),
        "total_sections": total_sections
    }


# =====================================================
# GET RESUME
# =====================================================
    
@router.get("/{resume_id}")
def get_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    sections = (
        db.query(ResumeSection)
        .filter(ResumeSection.resume_id == resume_id)
        .all()
    )

    response = {
        "id": resume.id,
        "title": resume.title or "",
        "industry": resume.industry or "",
        "name": resume.name or "",
        "email": resume.email or "",
        "phone": resume.phone or "",
        "linkedin": resume.linkedin or "",
        "summary": resume.summary or "",
        "skills": resume.skills or "",
        "photo": resume.photo or "",
        "template_type": resume.template_type or "simple_ats",
        "experiences": [],
        "education": [],
        "projects": [],
        "certifications": []
    }

    for section in sections:
        try:
            parsed_content = json.loads(section.content)
        except Exception:
            parsed_content = []

        if section.section_type == "experiences":
            response["experiences"] = parsed_content

        elif section.section_type == "education":
            response["education"] = parsed_content

        elif section.section_type == "projects":
            response["projects"] = parsed_content

        elif section.section_type == "certifications":
            response["certifications"] = parsed_content

    return response



# =====================================================
# SAVE RESUME                           
# =====================================================
@router.put("/save/{resume_id}")
def save_resume(
    resume_id: int,
    payload: ResumeSaveRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )

    payload_data = payload.model_dump(
        exclude_unset=True
    )

    resume_fields = {
        "title",
        "industry",
        "name",
        "email",
        "phone",
        "linkedin",
        "summary",
        "professional_summary",
        "skills",
        "photo",
        "template_type",
        "experience_level",
        "job_description",
        "suggested_technical_skills",
        "suggested_soft_skills",
        "suggested_keywords"
    }

    try:
        # Save normal resume fields
        for field_name in resume_fields:
            if field_name not in payload_data:
                continue

            if not hasattr(resume, field_name):
                continue

            value = payload_data[field_name]

            # Store AI suggestion lists as JSON text if needed
            if field_name in {
                "suggested_technical_skills",
                "suggested_soft_skills",
                "suggested_keywords"
            }:
                value = json.dumps(value or [])

            setattr(
                resume,
                field_name,
                value
            )

        # Save repeating sections separately
        sections_to_save = {
            "experiences": payload.experiences,
            "education": payload.education,
            "projects": payload.projects,
            "certifications": payload.certifications
        }

        for section_type, section_items in sections_to_save.items():
            existing_section = (
                db.query(ResumeSection)
                .filter(
                    ResumeSection.resume_id == resume_id,
                    ResumeSection.section_type == section_type
                )
                .first()
            )

            section_content = json.dumps(
                section_items or []
            )

            if existing_section:
                existing_section.content = section_content

            else:
                new_section = ResumeSection(
                    resume_id=resume_id,
                    section_type=section_type,
                    content=section_content
                )

                db.add(new_section)

        db.commit()
        db.refresh(resume)

        return {
            "message": "Resume saved successfully",
            "resume": {
                "id": resume.id,
                "title": resume.title or "",
                "industry": resume.industry or "",
                "name": resume.name or "",
                "email": resume.email or "",
                "phone": resume.phone or "",
                "linkedin": resume.linkedin or "",
                "summary": resume.summary or "",
                "professional_summary": (
                    getattr(
                        resume,
                        "professional_summary",
                        ""
                    )
                    or ""
                ),
                "skills": resume.skills or "",
                "photo": resume.photo or "",
                "template_type": (
                    resume.template_type
                    or "simple_ats"
                ),
                "experiences": payload.experiences,
                "education": payload.education,
                "projects": payload.projects,
                "certifications": payload.certifications
            }
        }

    except Exception as error:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unable to save resume: {str(error)}"
        ) from error

# =====================================================
# DOWNLOAD PDF
# =====================================================
@router.get("/download/{resume_id}")
def download_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    sections = (
        db.query(ResumeSection)
        .filter(
            ResumeSection.resume_id == resume_id
        )
        .all()
    )

    resolved_summary = (
        getattr(
            resume,
            "professional_summary",
            ""
        )
        or resume.summary
        or ""
    )

    normalized_template_type = str(
        resume.template_type
        or "simple_ats"
    ).strip().lower()

    normalized_template_type = (
        normalized_template_type
        .replace(" ", "_")
        .replace("-", "_")
    )

    resume_data = {
        "id": resume.id,
        "title": resume.title or "Untitled",
        "name": resume.name or "",
        "email": resume.email or "",
        "phone": resume.phone or "",
        "industry": resume.industry or "",
        "linkedin": resume.linkedin or "",

        "summary": resolved_summary,
        "professional_summary": resolved_summary,

        "skills": resume.skills or "",

        "template_type": normalized_template_type,

        "experiences": [],
        "education": [],
        "projects": [],
        "certifications": [],

        "photo": resume.photo or ""
    }

    for section in sections:
        try:
            parsed = (
                json.loads(section.content)
                if section.content
                else []
            )

        except (
            json.JSONDecodeError,
            TypeError
        ):
            parsed = []

        section_type = str(
            section.section_type
            or ""
        ).strip().lower()

        if section_type in {
            "experience",
            "experiences",
            "work_experience"
        }:
            target_key = "experiences"

        elif section_type in {
            "education",
            "educations"
        }:
            target_key = "education"

        elif section_type in {
            "project",
            "projects"
        }:
            target_key = "projects"

        elif section_type in {
            "certification",
            "certifications"
        }:
            target_key = "certifications"

        elif section_type in {
            "skills",
            "skill"
        }:
            if isinstance(parsed, dict):
                resume_data["skills"] = str(
                    parsed.get(
                        "description",
                        parsed.get(
                            "skills",
                            resume_data["skills"]
                        )
                    )
                    or ""
                ).strip()

            elif isinstance(parsed, list):
                extracted_skills = []

                for skill in parsed:
                    if isinstance(skill, dict):
                        skill_text = (
                            skill.get("name")
                            or skill.get("skill")
                            or skill.get("title")
                            or skill.get("description")
                            or ""
                        )
                    else:
                        skill_text = str(skill or "")

                    skill_text = skill_text.strip()

                    if skill_text:
                        extracted_skills.append(
                            skill_text
                        )

                resume_data["skills"] = ", ".join(
                    extracted_skills
                )

            elif isinstance(parsed, str):
                resume_data["skills"] = (
                    parsed.strip()
                )

            continue

        else:
            print(
                "DEBUG: No PDF mapping found for "
                f"section type: {section.section_type}"
            )
            continue

        if isinstance(parsed, list):
            for item in parsed:
                if isinstance(item, dict):
                    if item:
                        resume_data[target_key].append(
                            item
                        )

                elif item:
                    resume_data[target_key].append(
                        {
                            "description": str(item)
                        }
                    )

        elif isinstance(parsed, dict):
            if parsed:
                resume_data[target_key].append(
                    parsed
                )

    print(
        "PDF TEMPLATE:",
        resume_data["template_type"]
    )

    print(
        "PDF PROJECT COUNT:",
        len(resume_data["projects"])
    )

    print(
        "PDF EDUCATION COUNT:",
        len(resume_data["education"])
    )

    try:
        pdf_path = generate_resume_pdf(
            resume_data
        )

        if (
            not pdf_path
            or not os.path.exists(str(pdf_path))
        ):
            raise RuntimeError(
                "PDF file was not created on disk."
            )

        download_title = (
            resume.title
            or resume.name
            or "resume"
        )

        safe_download_title = "".join(
            character
            if character.isalnum()
            or character in {
                " ",
                "_",
                "-"
            }
            else ""
            for character in download_title
        ).strip()

        if not safe_download_title:
            safe_download_title = "resume"

        return FileResponse(
            path=str(pdf_path),
            media_type="application/pdf",
            filename=(
                f"{safe_download_title}.pdf"
            )
        )

    except Exception as error:
        print("PDF DOWNLOAD ERROR:")

        import traceback
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=(
                "PDF generation failed: "
                f"{str(error)}"
            )
        ) from error

# =====================================================
# ATS SCORE
# =====================================================

@router.post("/ats-score")
def ats_score(
    request: ATSRequest
):
    resume_text = str(
        request.resume_text or ""
    ).strip()

    job_description = str(
        request.job_description or ""
    ).strip()

    if not resume_text:
        raise HTTPException(
            status_code=400,
            detail="Resume text is required."
        )

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description is required."
        )

    try:
        result = calculate_ats_score(
            resume_text=resume_text,
            job_description=job_description
        )

        return {
            "ats_score": result["match_score"],
            "match_score": result["match_score"],
            "matched_keywords": result[
                "matched_keywords"
            ],
            "missing_keywords": result[
                "missing_keywords"
            ],
            "resume_keyword_count": result[
                "resume_keyword_count"
            ],
            "job_keyword_count": result[
                "job_keyword_count"
            ],
            "message": result["message"]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"ATS analysis failed: {str(error)}"
        )

# =====================================================
# Skills suggestion 
# =====================================================
@router.post(
    "/generate-summary-skills",
    response_model=GenerateSummarySkillsResponse,
    status_code=status.HTTP_200_OK
)
def generate_resume_summary_skills(
    request: GenerateSummarySkillsRequest,
    current_user=Depends(get_current_user)
):
    """
    Generate a professional summary and tailored skill recommendations.
    """

    try:
        result = generate_summary_and_skills(
            job_title=request.job_title,
            department=request.department,
            experience_level=request.experience_level,
            job_description=request.job_description,
            current_skills=request.current_skills,
            education=request.education,
            experience=request.experience
        )

        return GenerateSummarySkillsResponse(
            professional_summary=result[
                "professional_summary"
            ],
            technical_skills=result[
                "technical_skills"
            ],
            soft_skills=result[
                "soft_skills"
            ],
            keywords=result[
                "keywords"
            ]
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc)
        ) from exc

    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc)
        ) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=(
                "Unable to generate the professional summary "
                "and skill recommendations."
            )
        ) from exc  
 
# =====================================================
# RESUME SUGGESTIONS
# =====================================================   
    

@router.get("/suggestions/{resume_id}")
def resume_suggestions(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    sections = (
        db.query(ResumeSection)
        .filter(
            ResumeSection.resume_id == resume_id
        )
        .all()
    )

    full_text = ""

    for section in sections:
        full_text += f"\n{section.section_type}\n{section.content}\n"

    suggestions = analyze_resume_text(full_text)

    return {
    "resume_id": resume_id,
    "suggestions": suggestions,
    "resume_text": full_text
}
    
    
    
#=====================================================
# TAILOR RESUME
#=====================================================

@router.post("/tailor-resume")
def tailor_resume_endpoint(
    request: TailorResumeRequest
):
    resume_text = str(
        request.resume_text or ""
    ).strip()

    job_description = str(
        request.job_description or ""
    ).strip()

    if not resume_text:
        raise HTTPException(
            status_code=400,
            detail="Resume text is required."
        )

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description is required."
        )

    try:
        result = tailor_resume(
            resume_text=resume_text,
            job_description=job_description
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:
        print(
            "Tailoring runtime error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except Exception as error:
        print(
            "Tailoring unexpected error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Resume tailoring failed: "
                f"{str(error)}"
            )
        )
    
#=====================================================
# GAP ANALYSIS
#=====================================================

@router.post("/gap-analysis")
def gap_analysis(
    request: GapAnalysisRequest
):
    resume_text = str(
        request.resume_text or ""
    ).strip()

    job_description = str(
        request.job_description or ""
    ).strip()

    if not resume_text:
        raise HTTPException(
            status_code=400,
            detail="Resume text is required."
        )

    if not job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description is required."
        )

    try:
        result = analyze_gap(
            resume_text=resume_text,
            job_description=job_description
        )

        matched = result.get(
            "matched_skills",
            []
        )

        missing = result.get(
            "missing_skills",
            []
        )

        strengths = result.get(
            "strengths",
            []
        )

        recommendations = result.get(
            "recommendations",
            []
        )

        recommendation = result.get(
            "recommendation",
            ""
        )

        gap_analysis_text = (
            f"Matched skills: "
            f"{', '.join(matched) or 'None identified'}"
            f"\n\n"
            f"Missing skills: "
            f"{', '.join(missing) or 'None identified'}"
            f"\n\n"
            f"Recommendation: "
            f"{recommendation or 'Review the identified skill gaps.'}"
        )

        return {
            "ats_score": result.get(
                "ats_score",
                0
            ),
            "matched_skills": matched,
            "missing_skills": missing,
            "strengths": strengths,
            "recommendations":
                recommendations,
            "recommendation":
                recommendation,
            "gap_analysis":
                gap_analysis_text
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except Exception as error:
        print(
            "Gap-analysis error:",
            repr(error)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Gap analysis failed: "
                f"{str(error)}"
            )
        )
@router.delete("/delete/{resume_id}")
def delete_resume(
    resume_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    resume = (
        db.query(Resume)
        .filter(
            Resume.id == resume_id,
            Resume.user_id == current_user.id
        )
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    try:
        # Delete all sections connected to this resume first
        (
            db.query(ResumeSection)
            .filter(ResumeSection.resume_id == resume_id)
            .delete(synchronize_session=False)
        )

        # Delete the resume itself
        db.delete(resume)
        db.commit()

        return {
            "message": "Resume deleted successfully",
            "resume_id": resume_id
        }

    except Exception as error:
        db.rollback()

        print(
            f"Failed to delete resume {resume_id}:",
            str(error)
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to delete resume"
        )    