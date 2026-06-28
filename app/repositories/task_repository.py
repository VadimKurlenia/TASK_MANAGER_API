import aiosqlite, sqlite3
from app.errors import ConflictError

async def create_task(db: aiosqlite.Connection, task_data: dict):
    query = """INSERT INTO tasks (user_id, title, description, status, priority, deadline, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)"""

    async with db.execute(query, (task_data["user_id"], task_data["title"], task_data["description"], task_data["status"], task_data["priority"], task_data["deadline"], task_data["created_at"], task_data["updated_at"])) as cursor:
        await db.commit()
        task_id = cursor.lastrowid
    
    return {
        "id": task_id,
        **task_data
    }

async def update_task(db: aiosqlite.Connection, task_id: int, user_id: int, update_data: dict) -> None:
    set_clauses = []
    values = []

    for key, value in update_data.items():
        set_clauses.append(f"{key} = ?")
        values.append(value)
    
    values.extend([task_id, user_id])

    query = f"""UPDATE tasks
    SET {', '.join(set_clauses)}
    WHERE id = ? AND user_id = ?
    RETURNING id, user_id, title, status, priority, deadline, created_at, updated_at"""

    async with db.execute(query, values) as cursor:
        row = await cursor.fetchone()
    
    await db.commit()
    return dict(row) if row else None

async def delete_task(db: aiosqlite.Connection, task_id: int, user_id: int):
    query = """DELETE FROM tasks
    WHERE user_id = ? AND id = ?"""

    async with db.execute(query, (user_id, task_id)) as cursor:
        is_deleted = cursor.rowcount > 0
    
    await db.commit()
    return is_deleted

async def get_tasks_by_user_id(db: aiosqlite.Connection, user_id: int, status: str | None = None, priority: str | None = None, limit: int = 20, offset: int = 0) -> list[dict]:
    query_parts = ["""SELECT t.id, t.user_id, t.title, t.description, t.status, t.priority, t.deadline, t.created_at, t.updated_at,
                   GROUP_CONCAT(tg.name) as tags
                   FROM tasks t
                   LEFT JOIN task_tags tt ON t.id = tt.task_id
                   LEFT JOIN tags tg ON tt.tag_id = tg.id
                   WHERE t.user_id = ?"""]
    values = [user_id]

    if status:
        query_parts.append("AND t.status = ?")
        values.append(status)
    
    if priority:
        query_parts.append("AND t.priority = ?")
        values.append(priority)
    
    query_parts.append("GROUP BY t.id ORDER BY t.created_at DESC LIMIT ? OFFSET ?")
    values.extend([limit, offset])

    final_query = " ".join(query_parts)

    async with db.execute(final_query, values) as cursor:
        rows = await cursor.fetchall()
    
    result = []

    for row in rows:
        task_dict = dict(row)

        if task_dict["tags"]:
            task_dict["tags"] = task_dict["tags"].split(",")
        else:
            task_dict["tags"] = []
        
        result.append(task_dict)

    return result

async def attach_tag_to_task(db: aiosqlite.Connection, task_id: int, tag_id: int, user_id: int) -> bool:
    query = """INSERT INTO task_tags (task_id, tag_id)
    SELECT tasks.id, tags.id
    FROM tasks
    JOIN tags ON tags.id = ? AND tags.user_id = ?
    WHERE tasks.id = ? AND tasks.user_id = ?"""

    try:
        async with db.execute(query, (tag_id, user_id, task_id, user_id)) as cursor:
            await db.commit()
        
        return cursor.rowcount > 0
    except sqlite3.IntegrityError:
        raise ConflictError("This tag is already attached to this task")

async def detach_tag_from_task(db: aiosqlite.Connection, task_id: int, tag_id: int, user_id: int) -> bool:
    query = """DELETE FROM task_tags
    WHERE task_id = ? AND tag_id = ?
    AND task_id IN (SELECT id FROM tasks WHERE user_id = ?)"""

    async with db.execute(query, (task_id, tag_id, user_id)) as cursor:
        await db.commit()
    
    return cursor.rowcount > 0