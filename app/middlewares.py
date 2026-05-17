from aiohttp import web
from app.errors import AppError

@web.middleware
async def error_middleware(request: web.Request, handler):
    try:
        return await handler(request)
    except AppError as error:
        return web.json_response({"error": error.message}, status=error.status_code)
    except:
        return web.json_response({"error": "Internal server error"}, status=500)