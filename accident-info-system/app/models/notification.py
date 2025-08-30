from app import db
from datetime import datetime

class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    accident_id = db.Column(db.Integer, db.ForeignKey('accidents.id'), nullable=False)
    recipient = db.Column(db.String(150), nullable=False)  # e.g., email address or phone number
    channel = db.Column(db.String(20), nullable=False)  # SMS, Email
    status = db.Column(db.String(20), nullable=False)  # e.g., sent, failed
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Notification {self.id} for Accident {self.accident_id}>'
