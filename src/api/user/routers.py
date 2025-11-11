from typing import List

from fastapi import APIRouter
from pydantic import EmailStr

from src.api.user.schemas import UserResponseSchema, UserCreateSchema
from src.apps.user.get_all import UserGetAllUseCase
from src.apps.user.get_by_email import UserGetByEmailUseCase
from src.apps.user.registrate import UserRegistrateUseCase

router = APIRouter()

print("✅ User router is being imported!")

@router.get("/health")
async def health_check():
    return {"status": "ok"}

@router.get("/", status_code=200, response_model=List[UserResponseSchema])
async def get_all():
    return await UserGetAllUseCase().execute()

@router.get("/{user_email}", status_code=200, response_model=UserResponseSchema)
async def get_by_email(user_email: EmailStr) -> UserResponseSchema:
    return await UserGetByEmailUseCase().execute(user_email)

@router.post("/", status_code=201, response_model=UserResponseSchema)
async def registrate(user_data: UserCreateSchema) -> UserResponseSchema:
    return await UserRegistrateUseCase().execute(user_data)



# @router.get(
#     path="/me",
#     status_code=200,
#     response_model=UserResponseSchema,
#     dependencies=[Depends(HTTPBearer(auto_error=False))],
# )
# async def get_user_by_id(
#     request: Request,
#     use_case: FromDishka[UserGetByIdUseCase],
#     auth_jwt_service: FromDishka[GetCurrentUserService],
# ) -> UserResponseSchema:
#     user_id = await auth_jwt_service.get_current_user_id(request)
#     dto_out = await use_case.execute(user_id)
#     return UserApiMapper.dto_to_schema(dto_out)
