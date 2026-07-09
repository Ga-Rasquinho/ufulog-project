from pymongo import MongoClient

def build_connection():
    """
    """
    client = MongoClient("URL A DEFINIR")
    db = client["nome do banco"]
    users = db["tabela de usuarios"]

    return users