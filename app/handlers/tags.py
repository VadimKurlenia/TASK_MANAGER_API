from aiohttp import web
from app.schemas.tag import validate_create_tag_data
from app.services import tag_service

async def create_tag(request: web.Request) -> web.Response:
    data = await request.json()
    validated_data = validate_create_tag_data(data=data)
    
    db = request.app["db"]
    user = request["user"]

    tag = await tag_service.create_tag(db=db, data=validated_data, user_id=user["id"])
    return web.json_response(tag, status=201)

async def get_all_tags(request: web.Request) -> web.Response:
    db = request.app["db"]
    user = request["user"]

    tags = await tag_service.get_all_tags(db=db, user_id=user["id"])    
    return web.json_response({"tags": tags})

async def update_tag(request: web.Request) -> web.Response:
    tag_id = int(request.match_info["tag_id"])

    data = await request.json()
    validated_data = validate_create_tag_data(data)

    user = request["user"]
    db = request.app["db"]

    tag = await tag_service.update_tag(db=db, tag_id=tag_id, user_id=user["id"], data=validated_data)
    return web.json_response(tag)

async def delete_tag(request: web.Request) -> web.Response:
    tag_id = int(request.match_info["tag_id"])

    user = request["user"]
    db = request.app["db"]

    await tag_service.delete_tag(db=db, user_id=user["id"], tag_id=tag_id)
    return web.Response(status=204)