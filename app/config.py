import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    db_path: str = os.getenv("DB_PATH", "task_manager.db")
    jwt_secret: str = os.getenv("JWT_SECRET", "super-secret-development-key-that-is-32-bytes-long!")
    jwt_algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

config = Config()