from pydantic import BaseModel


class ResumeCreate(BaseModel):
    user_id: int
    title: str


class ResumeSectionCreate(BaseModel):
    resume_id: int
    section_type: str
    content: str


class ResumeSectionUpdate(BaseModel):
    content: str


class ImproveResumeRequest(BaseModel):
    section_id: int
 
class UserSignup(BaseModel):
    username: str
    full_name: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str