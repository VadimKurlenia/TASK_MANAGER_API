import aiosqlite

from pathlib import Path
from aiohttp import web
from app.config import config

async def init_db(app: web.Application) -> None:
    db = await aiosqlite.connect(config.db_path)
    db.row_factory = aiosqlite.Row

    await db.execute("PRAGMA foreign_keys = ON;")
    migrations_path = Path(__file__).parent / "migrations.sql"
    migrations_sql = migrations_path.read_text(encoding="utf-8")

    await db.executescript(migrations_sql)
    await db.commit()

    app["db"] = db

async def close_db(app: web.Application) -> None:
    db = app["db"]
    await db.close()