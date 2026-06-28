import aiosqlite

from app.utils.date_utils import utc_now_to_iso
from app.repositories import task_repository
from app.errors import NotFoundError

async def create_task(db: aiosqlite.Connection, user_id: int, data: dict) -> dict:
    created_at = utc_now_to_iso()

    task_data = {
        "user_id": user_id,
        **data,
        "created_at": created_at,
        "updated_at": created_at
    }

    task = await task_repository.create_task(db=db, task_data=task_data)
    return task

async def update_task(db: aiosqlite.Connection, user_id: int, task_id: int, data: dict) -> dict:
    data["updated_at"] = utc_now_to_iso()
    updated_task = await task_repository.update_task(db=db, task_id=task_id, user_id=user_id, update_data=data)

    if not updated_task:
        raise NotFoundError("Task not found")

    return updated_task

async def delete_task(db: aiosqlite.Connection, user_id: int, task_id: int) -> None:
    is_deleted = await task_repository.delete_task(db=db, task_id=task_id, user_id=user_id)

    if not is_deleted:
        raise NotFoundError("Task not found")

async def get_user_tasks(db: aiosqlite.Connection, user_id: int, status: str | None = None, priority: str | None = None, limit: int = 20, offset: int = 0) -> list[dict]:
    return await task_repository.get_tasks_by_user_id(db=db, user_id=user_id, status=status, priority=priority, limit=limit, offset=offset)

async def attach_tag(db: aiosqlite.Connection, task_id: int, tag_id: int, user_id: int) -> None:
    success = await task_repository.attach_tag_to_task(db=db, task_id=task_id, tag_id=tag_id, user_id=user_id)

    if not success:
        raise NotFoundError("Task or tag not found, or they don't belong to you")
    
async def detach_tag(db: aiosqlite.Connection, task_id: int, tag_id: int, user_id: int) -> None:
    success = await task_repository.detach_tag_from_task(db=db, task_id=task_id, tag_id=tag_id, user_id=user_id)

    if not success:
        raise NotFoundError("Tag is not attached to this task, or task not found")