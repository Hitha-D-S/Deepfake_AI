"""
DeepShield AI – Flask Application Factory
"""
import os
import logging
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv

from .database import db
from .utils.logger import setup_logger

load_dotenv()


def create_app():
    # Frontend build folder path
    frontend_dist_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'frontend', 'dist'))

    app = Flask(
        __name__,
        static_folder=os.path.join(frontend_dist_dir, 'assets'),
        static_url_path='/assets'
    )

    # ── Upload folder ──────────────────────────────────────────────────────────
    upload_dir = os.path.join(os.path.dirname(__file__), '..', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)

    # ── Configuration ──────────────────────────────────────────────────────────
    app.config["SECRET_KEY"]                  = os.getenv("SECRET_KEY", "deepshield-secret")
    app.config["JWT_SECRET_KEY"]              = os.getenv("JWT_SECRET_KEY", "deepshield-jwt-secret")
    app.config["SQLALCHEMY_DATABASE_URI"]     = os.getenv("DATABASE_URL", "sqlite:///deepshield.db")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_ACCESS_TOKEN_EXPIRES"]    = False
    app.config["MAX_CONTENT_LENGTH"]          = int(os.getenv("MAX_CONTENT_LENGTH", 52428800))  # 50 MB
    app.config["UPLOAD_FOLDER"]               = os.path.abspath(upload_dir)

    # ── Extensions ─────────────────────────────────────────────────────────────
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    JWTManager(app)
    db.init_app(app)

    # ── Logging ────────────────────────────────────────────────────────────────
    setup_logger()

    # ── Blueprints ─────────────────────────────────────────────────────────────
    from .routes.auth      import auth_bp
    from .routes.detection import detection_bp
    from .routes.user      import user_bp

    app.register_blueprint(auth_bp,      url_prefix="/api/auth")
    app.register_blueprint(detection_bp, url_prefix="/api")
    app.register_blueprint(user_bp,      url_prefix="/api")

    # ── Serve React SPA Catch-All ─────────────────────────────────────────────
    @app.route("/", defaults={"path": ""})
    @app.route("/<path:path>")
    def serve_frontend(path):
        if path.startswith("api/") or path.startswith("assets/"):
            return "Not Found", 404
        
        file_path = os.path.join(frontend_dist_dir, path)
        if path and os.path.exists(file_path) and os.path.isfile(file_path):
            return send_from_directory(frontend_dist_dir, path)
        return send_from_directory(frontend_dist_dir, "index.html")

    # ── Create DB tables ───────────────────────────────────────────────────────
    with app.app_context():
        db.create_all()
        logging.info("DeepShield DB tables ready.")

    return app

