from database.connection import build_connection
from werkzeug.security import generate_password_hash
    
_USERS = build_connection()


def find_user_by_email(email:str) -> dict:
    """
    
    Args:
        email (str): User e-mail
    
    Returns:
        dict: User dict
    """
    return _USERS.find_one({"email": email})


def insert_user(email:str, password:str) -> bool:
    """

    Args:
        email (str): User e-mail
        password(str): User password

    Returns:
        bool 
    """    
    user = {
        "email": email,
        "password": generate_password_hash(password)
    }   

    _USERS.insert_one(user)