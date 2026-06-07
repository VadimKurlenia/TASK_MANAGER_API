import aiosqlite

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

    query = """UPDATE tasks
    SET {', '.join(set_clauses)}
    WHERE id = ? AND user_id = ?
    RETURNING id, user_id, title, status, priority, deadline, created_at, updated_at"""

    async with db.execute(query, values) as cursor:
        await db.commit() 
        row = await cursor.fetchone()

    return dict(row) if row else None

async def get_tasks_by_user_id(db: aiosqlite.Connection, user_id: int, limit: int = 20, offset: int = 0) -> list[dict]:
    query = """SELECT id, user_id, title, description, status, priority, deadline, created_at, updated_at
    FROM tasks
    WHERE user_id = ?
    ORDER BY created_at DESC
    LIMIT ? OFFSET ?"""

    async with db.execute(query, (user_id, limit, offset)) as cursor:
        rows = await cursor.fetchall()
    
    return [dict(row) for row in rows]