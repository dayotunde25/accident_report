from app import db
from datetime import datetime

class Accident(db.Model):
    __tablename__ = 'accidents'

    id = db.Column(db.Integer, primary_key=True)
    reporter_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    location = db.Column(db.String(255), nullable=False)
    latitude = db.Column(db.Float, nullable=True)
    longitude = db.Column(db.Float, nullable=True)
    description = db.Column(db.Text, nullable=False)
    cause = db.Column(db.String(100), nullable=False)  # e.g., overspeeding, bad road, etc.
    severity = db.Column(db.String(50), nullable=False)  # e.g., minor, serious, fatal
    media_path = db.Column(db.String(255), nullable=True)  # Path to photo/video
    status = db.Column(db.String(50), default='pending', nullable=False)  # pending, verified, false
    reported_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    # Relationships
    victims = db.relationship('Victim', backref='accident', lazy='dynamic', cascade="all, delete-orphan")
    notifications = db.relationship('Notification', backref='accident', lazy='dynamic', cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Accident {self.id} at {self.location}>'
