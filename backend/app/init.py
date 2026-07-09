from flask import Flask
from backend.app.blueprints import BLUEPRINTS
import os
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.secret_key = os.get("KEY")

    for blueprint in BLUEPRINTS:
        app.register_blueprint(blueprint)

    return app