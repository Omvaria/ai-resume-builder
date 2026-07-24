from app.database import engine, Base
# Make sure to import all your models here so SQLAlchemy knows about them!
from app.models.user import User 
from app.models.resume import Resume
from app.models.resume_section import ResumeSection

print("Dropping old tables to clear schema mismatches...")
Base.metadata.drop_all(bind=engine)

print("Creating fresh tables...")
Base.metadata.create_all(bind=engine)

print("Database reset successfully!")