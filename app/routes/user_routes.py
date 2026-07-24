from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import  User
from app.schemas.user import (
    UserCreate,
    LoginRequest
)

from app.services.auth import (
    hash_password,
    verify_password,
    create_access_token
)

from app.utils.dependencies import (
    get_current_user
)
router = APIRouter(
    tags=["Authentication"]
)

# ----------------------------
# GET ALL USERS
# ----------------------------
@router.get("/users")
def get_users(
    db: Session = Depends(get_db)
):

    users = (
        db.query(User)
        .all()
    )
    return users


# ----------------------------
@router.get("/profile")
def profile(
    current_user: User = Depends(
        get_current_user
    )
):

    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }