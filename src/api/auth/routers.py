from fastapi import APIRouter

from src.api.auth.schemas import UserAuthSchema

router = APIRouter()

@router.get("/")
async def root():
    return {"message": "Hello auth"}

@router.post("/login", status_code=200)
async def login(user_data: UserAuthSchema):

    return {"message": "Hello auth"}
