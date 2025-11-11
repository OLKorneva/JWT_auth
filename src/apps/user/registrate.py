from fastapi import HTTPException

from src.api.user.schemas import UserCreateSchema, UserResponseSchema
from src.datas.user.repository import UserRepository


class UserRegistrateUseCase:

    async def execute(self, user_data: UserCreateSchema) -> UserResponseSchema:
        user =  await UserRepository().save(user_data)
        if user:
            return user
        else:
            raise HTTPException(status_code=404, detail="User with such email has been already registered")