from flask import Flask
from backend.routes.login import login_bp
import os
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.secret_key = os.get("KEY")

    app.register_blueprint(login_bp)

    return app