import os
from flask import Flask
from dotenv import load_dotenv
from .db import init_db_pool
from .routes import bp as routes_bp

def create_app():
    load_dotenv()
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-me")
    app.register_blueprint(routes_bp)
    init_db_pool()
    return app
