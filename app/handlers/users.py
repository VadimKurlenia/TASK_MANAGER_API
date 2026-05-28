from aiohttp import web

async def get_me(request: web.Request) -> web.Response:
    user = request["user"]

    return web.json_response({
        "id": user["id"],
        "email": user["email"],
        "created_at": user["created_at"]
    })