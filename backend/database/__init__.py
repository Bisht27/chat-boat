from flask import Flask

from config import Config
from backend.database.db import db


def create_app():

    app = Flask(
        __name__,
        template_folder="../frontend/templates",
        static_folder="../frontend/static",
    )

    app.config.from_object(Config)

    # Initialize Database
    db.init_app(app)

    with app.app_context():
        from backend.database.models import Conversation, Message
        db.create_all()

    # Register Blueprints
    from backend.routes.main import main_bp
    from backend.routes.chat import chat_bp
    from backend.routes.upload import upload_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(chat_bp, url_prefix="/api/chat")
    app.register_blueprint(upload_bp, url_prefix="/api/upload")

    return app