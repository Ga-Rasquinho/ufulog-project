from repositories.find_user import find_user_by_email, insert_user
from werkzeug.security import generate_password_hash, check_password_hash


def validate_login(email:str, password:str) -> bool:
    """
    Validate user login

    Args:
        email (str): User e-mail
        password (str): User password

    Returns:
        bool: Password exists (True or False)
    """
    user = find_user_by_email(email)
    
    if not user:
        return False

    return check_password_hash(user["password"], password)   


def create_user(email:str, password:str) -> bool:
    """

    Args:
        email (str): User e-mail
        password (str): User password

    Returns:
        bool: Bool (user exists or not)
    """
    user = find_user_by_email(email)

    if user:
        return True

    insert_user(email, password)

    return False

    