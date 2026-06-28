import aiosqlite
from app.repositories import tag_repository
from app.errors import NotFoundError

async def create_tag(db: aiosqlite.Connection, data: dict, user_id: int) -> dict:
    return await tag_repository.create_tag(db=db, name=data["name"], user_id=user_id)

async def get_all_tags(db: aiosqlite.Connection, user_id: int) -> list[dict]:
    return await tag_repository.get_all_tags(db=db, user_id=user_id)

async def update_tag(db: aiosqlite.Connection, tag_id: int, user_id: int, data: dict) -> dict:
    updated_tag = await tag_repository.update_tag(db=db, tag_id=tag_id, user_id=user_id, name=data["name"])

    if not updated_tag:
        raise NotFoundError("Tag not found")

    return updated_tag

async def delete_tag(db: aiosqlite.Connection, user_id: int, tag_id: int) -> None:
    is_deleted = await tag_repository.delete_tag(db=db, tag_id=tag_id, user_id=user_id)

    if not is_deleted:
        raise NotFoundError("Tag not found")