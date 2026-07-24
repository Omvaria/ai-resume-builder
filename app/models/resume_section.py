# app/models/resume_section.py - Ensure these imports are exact
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base # This is the critical line

class ResumeSection(Base):
    __tablename__ = "resume_sections"
    # ... rest of your code

    id: Mapped[int] = mapped_column(primary_key=True)
    resume_id: Mapped[int] = mapped_column(ForeignKey("resumes.id"))
    section_type: Mapped[str] = mapped_column()
    content: Mapped[str] = mapped_column()

    resume = relationship("Resume", back_populates="sections")