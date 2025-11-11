from fastapi import FastAPI
from src.api.user.routers import router as user_router
from src.api.auth.routers import router as auth_router

print("✅ src.api package is being imported!")

def init_routes(app: FastAPI) -> None:
    prefix: str = "/api/v1"
    app.include_router(router=user_router, prefix=f"{prefix}/users", tags=["Users"])
    app.include_router(router=auth_router, prefix=f"{prefix}/auth", tags=["Auth"])