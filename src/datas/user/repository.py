import datetime
from typing import List

from src.api.user.schemas import UserCreateSchema, UserResponseSchema


class UserRepository:
    fake_repo = [
        {
            'id': 1,
            'email': 'fenixa@inbox.ru',
            'first_name': 'Olesya',
            'last_name': 'Korneva',
            'created_at': '2025-11-06 12:54:23.995981',
            'updated_at': '2025-11-06 12:54:23.995981',
            'is_superuser': True,
            'is_active': True,
        },
        {
            'id': 2,
            'email': 'test@test.ru',
            'first_name': 'Test',
            'last_name': None,
            'created_at': '2025-11-06 12:54:23.995981',
            'updated_at': '2025-11-06 12:54:23.995981',
            'is_superuser': False,
            'is_active': False,
        },

    ]

    async def save(self, user: UserCreateSchema) -> UserResponseSchema | None:
        ids = []
        for bd_user in self.fake_repo:
            ids.append(bd_user.get('id'))
            if bd_user.get('email') == user.email:
                return None

        user_dict = user.model_dump()
        user_dict['id'] = max(ids) + 1
        user_dict.update(
            {
                'created_at': datetime.datetime.now(),
                'updated_at': datetime.datetime.now(),
                'is_superuser': True,
                'is_active': True,
            }
        )
        self.fake_repo.append(user_dict)

        return UserResponseSchema(**user_dict)


    async def get_all(self) -> List[UserResponseSchema]:
        res = []
        for user in self.fake_repo:
            res.append(
                UserResponseSchema(
                    first_name=user.get('first_name'),
                    last_name=user.get('last_name'),
                    email=user.get('email'),
                    created_at=user['created_at'],
                    updated_at=user['updated_at'],
                    is_superuser=user.get('is_superuser', False),
                    is_active=user.get('is_active', True)
                )
            )
        return res

    async def get_by_id(self, user_id: int) -> UserResponseSchema| None:
        for user in self.fake_repo:
            if user.get('id') == user_id:
                return UserResponseSchema(
                    first_name=user.get('first_name'),
                    last_name=user.get('last_name'),
                    email=user.get('email'),
                    created_at=user['created_at'],
                    updated_at=user['updated_at'],
                    is_superuser=user.get('is_superuser', False),
                    is_active=user.get('is_active', True)
                )

    async def get_by_email(self, email: str) -> UserResponseSchema| None:
        for user in self.fake_repo:
            if user.get('email') == email:
                return UserResponseSchema(
                    first_name=user.get('first_name'),
                    last_name=user.get('last_name'),
                    email=user.get('email'),
                    created_at=user['created_at'],
                    updated_at=user['updated_at'],
                    is_superuser=user.get('is_superuser', False),
                    is_active=user.get('is_active', True)
                )

    async def email_exists(self, email: str) -> bool:
        for user in self.fake_repo:
            if user.get('email') == email:
                return True
        return False

