from typing import Optional, List, TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.resume_section import ResumeSection


class Resume(Base):
    __tablename__ = "resumes"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    
    # Define linkedin ONLY ONCE here
    linkedin: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    
    title: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    industry: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    template_type: Mapped[Optional[str]] = mapped_column(String, default="simple_ats", nullable=True)

    name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    skills: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    photo: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    suggested_technical_skills: Mapped[Optional[list]] = mapped_column( JSON,nullable=True,default=list)
    suggested_soft_skills: Mapped[Optional[list]] = mapped_column(JSON,nullable=True,default=list)
    suggested_keywords: Mapped[Optional[list]] = mapped_column(JSON,nullable=True,default=list)
    user: Mapped["User"] = relationship("User", back_populates="resumes")
    sections: Mapped[List["ResumeSection"]] = relationship("ResumeSection", back_populates="resume", cascade="all, delete-orphan")