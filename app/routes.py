from aiohttp import web
from app.handlers import auth

async def health_check(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

def setup_routes(app: web.Application) -> None:
    app.router.add_get("/health", health_check)

    app.router.add_post("/auth/register", auth.register)
    app.router.add_post("/auth/login", auth.login)