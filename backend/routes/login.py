from flask import Blueprint, request, jsonify
from services.validate_user import validate_login

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.get("password")

    user = validate_login(email, password)

    if user:
        return jsonify({"msg": "Usuário Logado com Sucesso"}), 200
        

    return jsonify({"msg": "Usuário não encontrado"}), 400