from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    db_path: str = "task_manager.db"
    jwt_secret: str = "dev-secret"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

config = Config()