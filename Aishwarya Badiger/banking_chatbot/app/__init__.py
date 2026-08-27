from flask import Flask
from flask_cors import CORS
from .config import Config

def create_app(config_class=Config):
    app = Flask(__name__, template_folder='../templates', static_folder='../static')
    app.config.from_object(config_class)
    CORS(app)

    # Register Blueprints
    from .routes.chat_routes import chat_bp
    app.register_blueprint(chat_bp)

    return app
