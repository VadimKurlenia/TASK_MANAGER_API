import aiosqlite

async def get_user_by_email(db: aiosqlite.Connection, email: str) -> dict | None:
    query = """
    SELECT id, email, password_hash, created_at
    FROM users
    WHERE email = ?"""

    async with db.execute(query, (email,)) as cursor:
        row = await cursor.fetchone()

    return dict(row) if row else None

async def get_user_by_id(db: aiosqlite.Connection, id: int) -> dict | None:
    query = """
    SELECT id, email, password_hash, created_at
    FROM users
    WHERE id = ?"""

    async with db.execute(query, (id,)) as cursor:
        row = await cursor.fetchone()
    
    return dict(row) if row else None

async def create_user(db: aiosqlite.Connection, email: str, password_hash: str, created_at: str) -> dict:
    query = """INSERT INTO users (email, password_hash, created_at)
    VALUES (?, ?, ?)"""

    async with db.execute(query, (email, password_hash, created_at)) as cursor:
        await db.commit()
        user_id = cursor.lastrowid
    
    return {
        "id": user_id,
        "email": email,
        "created_at": created_at
    }