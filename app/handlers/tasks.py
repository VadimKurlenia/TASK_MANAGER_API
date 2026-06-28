from aiohttp import web
from app.errors import ValidationError

from app.schemas.task import validate_create_task_data, validate_update_task_data
from app.services import task_service

async def create_task(request: web.Request) -> web.Response:
    data = await request.json()
    validated_data = validate_create_task_data(data=data)

    user = request["user"]
    db = request.app["db"]

    task = await task_service.create_task(db=db, user_id=user["id"], data=validated_data)
    return web.json_response(task, status=201)

async def update_task(request: web.Request) -> web.Response:
    task_id = int(request.match_info["task_id"])

    data = await request.json()
    validated_data = validate_update_task_data(data)

    user = request["user"]
    db = request.app["db"]

    task = await task_service.update_task(db=db, user_id=user["id"], task_id=task_id, data=validated_data)
    return web.json_response(task)

async def delete_task(request: web.Request) -> web.Response:
    task_id = int(request.match_info["task_id"])

    user = request["user"]
    db = request.app["db"]

    await task_service.delete_task(db=db, user_id=user["id"], task_id=task_id)
    return web.Response(status=204)

async def get_user_tasks(request: web.Request) -> web.Response:
    db = request.app["db"]
    user = request["user"]

    status = request.query.get("status")
    priority = request.query.get("priority")

    try:
        limit = int(request.query.get("limit", 20))
        offset = int(request.query.get("offset", 0))
    except ValueError:
        raise ValidationError("Limit and offset must be numbers")
    
    tasks = await task_service.get_user_tasks(db=db, user_id=user["id"], status=status, priority=priority, limit=limit, offset=offset)
    return web.json_response({"tasks": tasks})

async def attach_tag(request: web.Request) -> web.Response:
    task_id = int(request.match_info["task_id"])
    data = await request.json()

    tag_id = data.get("tag_id")

    if not tag_id or not isinstance(tag_id, int):
        raise ValidationError("Tag's id is required and must be an integer")
    
    user = request["user"]
    db = request.app["db"]

    await task_service.attach_tag(db=db, task_id=task_id, tag_id=tag_id, user_id=user["id"])
    return web.Response(status=204)

async def detach_tag(request: web.Request) -> web.Response:
    task_id = int(request.match_info["task_id"])
    tag_id = int(request.match_info["tag_id"])

    user = request["user"]
    db = request.app["db"]

    await task_service.detach_tag(db=db, task_id=task_id, tag_id=tag_id, user_id=user["id"])
    return web.Response(status=204)