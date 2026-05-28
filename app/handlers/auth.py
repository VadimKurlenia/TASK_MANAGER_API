from aiohttp import web

from app.schemas.auth import validate_register_data, validate_login_data
from app.services.auth_service import register_user, authenticate_user
from app.utils.security import create_access_token

async def register(request: web.Request) -> web.Response:
    data = await request.json()
    validated_data = validate_register_data(data)

    db = request.app["db"]
    user = await register_user(db=db, email=validated_data["email"], password=validated_data["password"])

    return web.json_response(user, status=201)

async def login(request: web.Request) -> web.Response:
    data = await request.json()
    validated_data = validate_login_data(data)

    db = request.app["db"]
    user = await authenticate_user(db=db, email=validated_data["email"], password=validated_data["password"])

    access_token = create_access_token(user_id=user["id"])
    return web.json_response({"access_token": access_token, "token_type": "bearer"})