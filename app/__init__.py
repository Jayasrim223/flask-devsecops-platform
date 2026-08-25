from flask import Flask


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def home():
        return {
            "message": "Flask DevSecOps Platform",
            "status": "running"
        }

    @app.get("/health")
    def health():
        return {
            "status": "healthy"
        }

    return app
