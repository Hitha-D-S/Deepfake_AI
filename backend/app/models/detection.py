"""
DeepShield AI – Detection History Model
"""
import json
from datetime import datetime, timezone
from ..database import db


class DetectionHistory(db.Model):
    __tablename__ = "detection_history"

    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    filename     = db.Column(db.String(255), nullable=False)
    original_name = db.Column(db.String(255), nullable=False)
    media_type   = db.Column(db.String(20), nullable=False)   # image | video | audio
    verdict      = db.Column(db.String(10), nullable=False)   # REAL | FAKE
    confidence   = db.Column(db.Float, nullable=False)
    details_json = db.Column(db.Text, default="{}")
    file_size    = db.Column(db.Integer, default=0)
    timestamp    = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    user = db.relationship("User", back_populates="detections")

    def to_dict(self):
        return {
            "id":            self.id,
            "user_id":       self.user_id,
            "filename":      self.filename,
            "original_name": self.original_name,
            "media_type":    self.media_type,
            "verdict":       self.verdict,
            "confidence":    self.confidence,
            "details":       json.loads(self.details_json or "{}"),
            "file_size":     self.file_size,
            "timestamp":     self.timestamp.isoformat() if self.timestamp else None,
        }
