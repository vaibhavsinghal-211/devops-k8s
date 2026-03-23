from fastapi import APIRouter
from app.models.user import User

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def get_users():
    return {"users": ["John", "Jane"]}

@router.post("/")
def create_user(user: User):
    return {
        "message": "User created",
        "user": user
    }