import uvicorn

from fastapi import FastAPI

from src.api import init_routes
from src.config import settings


def create_app() -> FastAPI:
    app = FastAPI()
    init_routes(app)
    return app

app = create_app()


if __name__ == "__main__":
    uvicorn.run(
        app='src.main:app',
        host=settings.server.host,
        port=settings.server.port,
        reload=settings.server.RELOAD,
        use_colors=settings.server.USE_COLORS,
        log_level=settings.server.LOG_LEVEL,
    )
