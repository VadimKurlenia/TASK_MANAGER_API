from aiohttp import web
from app.handlers import auth, users, tasks

async def health_check(request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})

def setup_routes(app: web.Application) -> None:
    app.router.add_get("/health", health_check)

    app.router.add_post("/auth/register", auth.register)
    app.router.add_post("/auth/login", auth.login)

    app.router.add_get("/users/me", users.get_me)
    app.router.add_get("/tasks", tasks.get_user_tasks)

    app.router.add_post("/tasks", tasks.create_task)
    app.router.add_patch("/tasks/{task_id:\d+}", tasks.update_task)
    app.router.add_delete("/tasks/{task_id:\d+}", tasks.delete_task)