# import traceback

from aiohttp import web
from app.errors import AppError, UnauthorizedError

from app.utils.security import decode_access_token
from app.repositories.user_repository import get_user_by_id

PUBLIC_PATHS = { "/health", "/auth/register", "/auth/login" }

@web.middleware
async def error_middleware(request: web.Request, handler):
    try:
        return await handler(request)
    except AppError as error:
        return web.json_response({"error": error.message}, status=error.status_code)
    except Exception as error:
        # traceback.print_exc()
        return web.json_response({"error": "Internal server error"}, status=500)

@web.middleware
async def auth_middleware(request: web.Request, handler):
    if request.path in PUBLIC_PATHS:
        return await handler(request)
    
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        raise UnauthorizedError("Missing Authorization header")
    
    if not auth_header.startswith("Bearer "):
        raise UnauthorizedError("Invalid Authorization header")
    
    token = auth_header.removeprefix("Bearer ").strip()

    if not token:
        raise UnauthorizedError("Missing token")
    
    payload = decode_access_token(token)
    user_id = payload.get("user_id")

    if not user_id:
        raise UnauthorizedError("Invalid token payload")
    
    db = request.app["db"]
    user = await get_user_by_id(db, user_id)

    if not user:
        raise UnauthorizedError("User not found")
    
    request["user"] = user
    return await handler(request)