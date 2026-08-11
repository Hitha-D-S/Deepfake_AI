"""
DeepShield AI – Detection Routes (image only: JPG / PNG)
POST   /api/detect           – Upload & analyse image
GET    /api/history          – User detection history
GET    /api/history/<id>     – Single record
DELETE /api/history/<id>     – Delete record
GET    /api/report/<id>      – Download PDF
GET    /api/stats            – User statistics
"""
import json
import logging
import io
from flask import Blueprint, request, jsonify, current_app, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity

from ..database import db
from ..models.user      import User
from ..models.detection import DetectionHistory
from ..ai.ensemble      import run_detection
from ..utils.file_helpers import (
    is_allowed, get_media_type, save_temp_file, cleanup_file
)
from ..utils.pdf_generator import generate_detection_pdf

detection_bp = Blueprint("detection", __name__)
logger       = logging.getLogger(__name__)


@detection_bp.route("/detect", methods=["POST"])
@jwt_required()
def detect():
    """Upload a JPG or PNG image and run deepfake detection."""
    user_id = int(get_jwt_identity())

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded. Include a 'file' field."}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not is_allowed(file.filename):
        return jsonify({
            "error": "Only JPG and PNG images are supported."
        }), 415

    media_type    = get_media_type(file.filename)   # always "image"
    upload_folder = current_app.config["UPLOAD_FOLDER"]

    filepath = None
    try:
        filepath, unique_name = save_temp_file(file, upload_folder)
        file_size = __import__('os').path.getsize(filepath)

        logger.info(f"User {user_id} uploaded {file.filename} ({file_size} bytes)")

        result = run_detection(filepath, media_type, original_name=file.filename)

        record = DetectionHistory(
            user_id       = user_id,
            filename      = unique_name,
            original_name = file.filename,
            media_type    = media_type,
            verdict       = result["verdict"],
            confidence    = result["confidence"],
            details_json  = json.dumps({
                "analysis":         result.get("analysis", {}),
                "summary":          result.get("summary", {}),
                "fake_probability": result.get("fake_probability", 0),
            }),
            file_size = file_size,
        )
        db.session.add(record)
        db.session.commit()

        logger.info(
            f"Detection: {result['verdict']} ({result['confidence']}%) "
            f"for {file.filename} (user {user_id})"
        )

        return jsonify({
            "id":               record.id,
            "verdict":          result["verdict"],
            "confidence":       result["confidence"],
            "fake_probability": result.get("fake_probability", 0),
            "media_type":       media_type,
            "original_name":    file.filename,
            "analysis":         result.get("analysis", {}),
            "summary":          result.get("summary", {}),
            "timestamp":        record.timestamp.isoformat(),
        }), 200

    except Exception as e:
        logger.error(f"Detection error for user {user_id}: {e}")
        return jsonify({"error": f"Detection failed: {str(e)}"}), 500

    finally:
        cleanup_file(filepath)


@detection_bp.route("/history", methods=["GET"])
@jwt_required()
def history():
    user_id  = int(get_jwt_identity())
    page     = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 20, type=int), 50)

    pagination = (
        DetectionHistory.query
        .filter_by(user_id=user_id)
        .order_by(DetectionHistory.timestamp.desc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )

    return jsonify({
        "history":  [r.to_dict() for r in pagination.items],
        "total":    pagination.total,
        "page":     page,
        "pages":    pagination.pages,
        "per_page": per_page,
    }), 200


@detection_bp.route("/history/<int:record_id>", methods=["GET"])
@jwt_required()
def history_detail(record_id):
    user_id = int(get_jwt_identity())
    record  = DetectionHistory.query.filter_by(
        id=record_id, user_id=user_id
    ).first_or_404()
    return jsonify(record.to_dict()), 200


@detection_bp.route("/history/<int:record_id>", methods=["DELETE"])
@jwt_required()
def delete_history(record_id):
    user_id = int(get_jwt_identity())
    record  = DetectionHistory.query.filter_by(
        id=record_id, user_id=user_id
    ).first_or_404()
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    cleanup_file(__import__('os').path.join(upload_folder, record.filename))
    db.session.delete(record)
    db.session.commit()
    return jsonify({"message": "Record deleted."}), 200


@detection_bp.route("/report/<int:record_id>", methods=["GET"])
@jwt_required()
def download_report(record_id):
    user_id = int(get_jwt_identity())
    user    = User.query.get_or_404(user_id)
    record  = DetectionHistory.query.filter_by(
        id=record_id, user_id=user_id
    ).first_or_404()

    pdf_bytes = generate_detection_pdf(user.name, record.to_dict())
    return send_file(
        io.BytesIO(pdf_bytes),
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"deepshield_report_{record_id}.pdf",
    )


@detection_bp.route("/stats", methods=["GET"])
@jwt_required()
def stats():
    user_id = int(get_jwt_identity())
    records = DetectionHistory.query.filter_by(user_id=user_id).all()

    total      = len(records)
    fake_count = sum(1 for r in records if r.verdict == "FAKE")
    doc_count  = sum(1 for r in records if r.verdict == "DOCUMENT")
    real_count = total - fake_count - doc_count
    avg_conf   = round(sum(r.confidence for r in records) / total, 2) if total else 0

    return jsonify({
        "total":           total,
        "fake":            fake_count,
        "real":            real_count,
        "documents":       doc_count,
        "avg_confidence":  avg_conf,
    }), 200
