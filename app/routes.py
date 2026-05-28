from aiohttp import web
from app.handlers import auth
from app.handlers import users

async def health_check(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

def setup_routes(app: web.Application) -> None:
    app.router.add_get("/health", health_check)

    app.router.add_post("/auth/register", auth.register)
    app.router.add_post("/auth/login", auth.login)

    app.router.add_get("/users/me", users.get_me)