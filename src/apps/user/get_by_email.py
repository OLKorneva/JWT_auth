from fastapi import HTTPException

from pydantic import EmailStr

from src.datas.user.repository import UserRepository


class UserGetByEmailUseCase:

    async def execute(self, user_email: EmailStr):
        user =  await UserRepository().get_by_email(str(user_email))
        if user:
            return user
        else:
            raise HTTPException(status_code=404, detail="User not found")
