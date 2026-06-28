from aiohttp import web
from app.handlers import auth, users, tasks, tags

async def health_check(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

def setup_routes(app: web.Application) -> None:
    app.router.add_get("/health", health_check)

    app.router.add_post("/auth/register", auth.register)
    app.router.add_post("/auth/login", auth.login)
    app.router.add_get("/users/me", users.get_me)

    app.router.add_post("/tasks", tasks.create_task)
    app.router.add_get("/tasks", tasks.get_user_tasks)
    app.router.add_patch(r"/tasks/{task_id:\d+}", tasks.update_task)
    app.router.add_delete(r"/tasks/{task_id:\d+}", tasks.delete_task)

    app.router.add_post("/tags", tags.create_tag)
    app.router.add_get("/tags", tags.get_all_tags)
    app.router.add_patch(r"/tags/{tag_id:\d+}", tags.update_tag)
    app.router.add_delete(r"/tags/{tag_id:\d+}", tags.delete_tag)

    app.router.add_post(r"/tasks/{task_id:\d+}/tags", tasks.attach_tag)
    app.router.add_delete(r"/tasks/{task_id:\d+}/tags/{tag_id:\d+}", tasks.detach_tag)