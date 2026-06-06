import bcrypt
import jwt
from datetime import datetime, timedelta, timezone

from app.config import config
from app.errors import UnauthorizedError

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password_bytes, salt)

    return password_hash.decode("utf-8")

def verify_password(password: str, password_hash: str) -> bool:
    password_bytes = password.encode("utf-8")
    password_hash_bytes = password_hash.encode("utf-8")

    return bcrypt.checkpw(password=password_bytes, hashed_password=password_hash_bytes)

def create_access_token(user_id: int) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=config.access_token_expire_minutes)

    payload = {
        "user_id": user_id,
        "exp": expires_at
    }

    token = jwt.encode(payload=payload, key=config.jwt_secret, algorithm=config.jwt_algorithm)
    return token

def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(jwt=token, key=config.jwt_secret, algorithms=[config.jwt_algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        raise UnauthorizedError("Token has expired")
    except jwt.InvalidTokenError:
        raise UnauthorizedError("Invalid token")