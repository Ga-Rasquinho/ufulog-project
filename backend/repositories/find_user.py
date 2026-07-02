from pymongo import MongoClient

client = MongoClient("URL A DEFINIR")
db = client["nome do banco"] #lembre do mgprd01 ou algo do tipo
users = db["tabela de usuarios"]

def find_user_by_email(email):
    return users.find_one({"email": email})