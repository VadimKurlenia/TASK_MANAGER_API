from app.errors import ValidationError

def validate_register_data(data: dict) -> dict:
    email = data.get("email")
    password = data.get("password")

    if not email:
        raise ValidationError("Email is required")
    
    if " " in email:
        raise ValidationError("Email can not be include spaces")
    
    if not isinstance(email, str):
        raise ValidationError("Email must me a string")

    if "@" not in email:
        raise ValidationError("Invalid email")
    
    if not password:
        raise ValidationError("Password is required")
    
    if " " in password:
        raise ValidationError("Password can not be include spaces")
    
    if not isinstance(password, str):
        raise ValidationError("Password must be a string")
    
    if len(password) < 6:
        raise ValidationError("Password must be at least 6 characters")
    
    return {
        "email": email.lower(),
        "password": password
    }

def validate_login_data(data: dict) -> dict:
    email = data.get("email")
    password = data.get("password")

    if not email:
        raise ValidationError("Email is required")
    
    if " " in email:
        raise ValidationError("Email can not be include spaces")
    
    if not password:
        raise ValidationError("Password is required")
    
    if " " in password:
        raise ValidationError("Password can not be include spaces")

    return {
        "email": email.lower(),
        "password": password
    }