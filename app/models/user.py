from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, nullable=False)

    full_name = Column(String, nullable=True)

    email = Column(String, unique=True, index=True, nullable=False)

    password = Column(String, nullable=False)

    resumes = relationship(
        "Resume",
        back_populates="user"
    )