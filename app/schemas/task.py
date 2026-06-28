from datetime import datetime
from app.errors import ValidationError

ALLOWED_STATUSES = {"todo", "in_progress", "done", "cancelled"}
ALLOWED_PRIORITIES = {"low", "medium", "high", "urgent"}

def check_title(title: str) -> str:
    if not isinstance(title, str):
        raise ValidationError("Title must be string")
    
    title = title.strip()

    if not title:
        raise ValidationError("Title can not be empty or just spaces")

    if len(title) > 200:
        raise ValidationError("Title is too long")
    
    return title

def check_description(description: str | None) -> str:
    if description is not None and not isinstance(description, str):
        raise ValidationError("Description must be a string")
    
    return description

def check_status(status: str) -> str:
    if status not in ALLOWED_STATUSES:
        raise ValidationError("Invalid status")
    
    return status

def check_priority(priority: str) -> str:
    if priority not in ALLOWED_PRIORITIES:
        raise ValidationError("Invalid priority")

    return priority

def check_deadline(deadline: str) -> str:
    if deadline is not None:
        try:
            datetime.fromisoformat(deadline)
        except ValueError:
            raise ValidationError("Invalid deadline format")
        
    return deadline

def validate_create_task_data(data: dict) -> dict:
    validated_data = {
        "title": check_title(data.get("title")),
        "description": check_description(data.get("description")),
        "status": check_status(data.get("status", "todo")),
        "priority": check_priority(data.get("priority", "medium")),
        "deadline": check_deadline(data.get("deadline"))
    }

    return validated_data

def validate_update_task_data(data: dict) -> dict:
    validated_data = {}

    if "title" in data:
        validated_data["title"] = check_title(data["title"])

    if "description" in data:
        validated_data["description"] = check_description(data["description"])

    if "status" in data:
        validated_data["status"] = check_status(data["status"])

    if "priority" in data:
        validated_data["priority"] = check_priority(data["priority"])
    
    if "deadline" in data:
        validated_data["deadline"] = check_deadline(data["deadline"])
    
    if not validated_data:
        raise ValidationError("No valid fields to update")
    
    return validated_data