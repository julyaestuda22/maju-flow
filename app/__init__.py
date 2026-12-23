from flask import Flask
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    from app.routes.requests import requests_bp
    app.register_blueprint(requests_bp)

    from app.routes.dashboard import dashboard_bp
    app.register_blueprint(dashboard_bp)

    @app.route("/health")
    def health():
        return {
            "status": "online",
            "application": "Maju Flow"
        }

    return app
