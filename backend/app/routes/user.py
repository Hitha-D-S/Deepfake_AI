"""
DeepShield AI – User Routes
GET  /api/profile
PUT  /api/profile
"""
import logging
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from ..database import db
from ..models.user import User
from ..utils.auth_helpers import hash_password, verify_password

user_bp = Blueprint("user", __name__)
logger  = logging.getLogger(__name__)


@user_bp.route("/profile", methods=["GET"])
@jwt_required()
def get_profile():
    user_id = int(get_jwt_identity())
    user    = User.query.get_or_404(user_id)
    return jsonify({"user": user.to_dict()}), 200


@user_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():
    user_id = int(get_jwt_identity())
    user    = User.query.get_or_404(user_id)
    data    = request.get_json()

    name = data.get("name", "").strip()
    if name:
        user.name = name

    current_password = data.get("current_password", "")
    new_password     = data.get("new_password", "")

    if current_password and new_password:
        if not verify_password(current_password, user.password):
            return jsonify({"error": "Current password is incorrect."}), 400
        if len(new_password) < 6:
            return jsonify({"error": "New password must be at least 6 characters."}), 400
        user.password = hash_password(new_password)

    db.session.commit()
    logger.info(f"Profile updated for user {user_id}")
    return jsonify({"user": user.to_dict(), "message": "Profile updated successfully."}), 200
