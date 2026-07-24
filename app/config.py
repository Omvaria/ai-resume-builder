import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

class Settings:
    PROJECT_NAME: str = "AI Resume Builder"
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    
    # Fetch the database connection string. 
    # Providing a safe fallback to your resume_db if the .env variable isn't found.
    DATABASE_URL: str | None = os.getenv(
        "DATABASE_URL", 
        "postgresql://postgres:password@localhost:5432/resume_db"
    )

# Create an instance to be imported in other files
settings = Settings()