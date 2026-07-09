from flask import Blueprint, request, jsonify
from backend.services.user_service import validate_login, create_user


user_bp = Blueprint("user", __name__)


@user_bp.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.get("password")

    user = validate_login(email, password)

    if user:
        return jsonify({"msg": "Usuário Logado com Sucesso"}), 200
        

    return jsonify({"msg": "Usuário não encontrado"}), 400


@user_bp.route("/sign_up", methods=["POST"])
def sign_up():
    email = request.form.get("email")
    password = request.form.get("password")

    create_successfully = create_user(email, password)

    if not create_successfully:
        return jsonify({"msg": "Dados inválidos"}), 400

    return jsonify({"msg": "Usuário criado com sucesso"}), 201


