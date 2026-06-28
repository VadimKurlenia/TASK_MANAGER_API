from app.errors import ValidationError

def validate_create_tag_data(data: dict) -> dict:
    tag_name = data.get("name")

    if not isinstance(tag_name, str):
        raise ValidationError("Tag name must be string")

    tag_name = tag_name.strip().lower()

    if not tag_name:
        raise ValidationError("Tag name can not be empty or just spaces")
    
    if len(tag_name) > 50:
        raise ValidationError("Tag name is too long")
    
    return {"name": tag_name}