import aiosqlite

from app.errors import ConflictError, UnauthorizedError
from app.repositories.user_repository import get_user_by_email, create_user

from app.utils.security import hash_password, verify_password
from app.utils.date_utils import utc_now_to_iso

async def register_user(db: aiosqlite.Connection, email: str, password: str) -> dict:
    existing_user = await get_user_by_email(db=db, email=email)

    if existing_user:
        raise ConflictError("User with this email already exists")
    
    password_hash = hash_password(password=password)
    created_at = utc_now_to_iso()

    user = await create_user(db=db, email=email, password_hash=password_hash, created_at=created_at)
    return user

async def authenticate_user(db: aiosqlite.Connection, email: str, password: str) -> dict:
    user = await get_user_by_email(db=db, email=email)

    if not user:
        raise UnauthorizedError("Invalid email or password")
    
    is_password_valid = verify_password(password=password, password_hash=user["password_hash"])

    if not is_password_valid:
        raise UnauthorizedError("Invalid email or password")
    
    return user