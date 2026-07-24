from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from app.database import Base


class AIAnalysis(Base):

    __tablename__ = "ai_analysis"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    analysis = Column(
        String,
        nullable=False
    )

    resume_section_id = Column(
        Integer,
        ForeignKey(
            "resume_sections.id"
        )
    )