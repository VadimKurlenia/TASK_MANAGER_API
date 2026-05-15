from aiohttp import web

async def health_check(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

def setup_routes(app: web.Application) -> None:
    app.router.add_get("/health", health_check)