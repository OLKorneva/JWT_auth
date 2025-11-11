from fastapi import HTTPException

from src.datas.user.repository import UserRepository


class UserGetAllUseCase:

    async def execute(self):
        user =  await UserRepository().get_all()
        if user:
            return user
        else:
            raise HTTPException(status_code=404, detail="Nobody registered as user yet")