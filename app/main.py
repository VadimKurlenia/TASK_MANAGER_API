from aiohttp import web
from app.routes import setup_routes

from app.db.connection import init_db, close_db
from app.middlewares import error_middleware, auth_middleware

def create_app() -> web.Application:
    app = web.Application(middlewares=[error_middleware, auth_middleware])
    setup_routes(app)

    app.on_startup.append(init_db)
    app.on_cleanup.append(close_db)

    return app

if __name__ == "__main__":
    web.run_app(create_app(), host="127.0.0.1", port=8080)