from repositories.find_user import find_user_by_email

def validate_login(email, password) -> bool:
    """
    Validate user login

    Args:
        email (str): User e-mail
        password (str): User password

    Returns:
        bool
    """
    user = find_user_by_email(email)
    
    if not user or user["password"] != password:
        return False
    
    return True   
