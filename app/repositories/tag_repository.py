import aiosqlite, sqlite3
from app.errors import ConflictError

async def create_tag(db: aiosqlite.Connection, name: str, user_id: int) -> dict:
    query = """INSERT INTO tags (name, user_id)
    VALUES (?, ?)
    RETURNING id, name, user_id"""

    try:
        async with db.execute(query, (name, user_id)) as cursor:
            row = await cursor.fetchone()
        
        await db.commit()
        return dict(row) if row else None
    except sqlite3.IntegrityError:
        raise ConflictError(f"Tag '{name}' already exists")

async def get_all_tags(db: aiosqlite.Connection, user_id: int) -> list[dict]:
    query = """SELECT id, name FROM tags WHERE user_id = ? ORDER BY name ASC"""

    async with db.execute(query, (user_id,)) as cursor:
        rows = await cursor.fetchall()
    
    return [dict(row) for row in rows]

async def update_tag(db: aiosqlite.Connection, tag_id: int, user_id: int, name: str) -> None:
    query = """UPDATE tags
    SET name = ?
    WHERE id = ? AND user_id = ?
    RETURNING id, name, user_id"""

    async with db.execute(query, (name, tag_id, user_id)) as cursor:
        row = await cursor.fetchone()
    
    await db.commit()
    return dict(row) if row else None

async def delete_tag(db: aiosqlite.Connection, tag_id: int, user_id: int):
    query = """DELETE FROM tags
    WHERE user_id = ? AND id = ?"""

    async with db.execute(query, (user_id, tag_id)) as cursor:
        is_deleted = cursor.rowcount > 0
    
    await db.commit()
    return is_deleted