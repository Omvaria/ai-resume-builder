from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from app.routes.auth import router as auth_router
from app.routes.resume import router as resume_router
from app.routes.user_routes import router as user_router
from app.routes.ai import router as ai_router

# Import models before create_all so SQLAlchemy
# knows about every table.
from app.models.resume import Resume
from app.models.resume_section import ResumeSection
from app.models.user import User


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="AI Resume Builder API",
    description=(
        "AI Resume Builder Dissertation Project"
    ),
    version="2.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(
    ai_router
)

app.include_router(
    auth_router
)

app.include_router(
    resume_router,
    prefix="/resumes"
)

app.include_router(
    user_router,
    prefix="/users"
)


@app.get("/")
def root():
    return {
        "message":
            "AI Resume Builder API Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }