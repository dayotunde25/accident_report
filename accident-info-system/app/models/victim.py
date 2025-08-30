from app import db
from datetime import datetime

class Victim(db.Model):
    __tablename__ = 'victims'

    id = db.Column(db.Integer, primary_key=True)
    accident_id = db.Column(db.Integer, db.ForeignKey('accidents.id'), nullable=False)
    name = db.Column(db.String(150), nullable=True)  # Name might not be known initially
    age = db.Column(db.Integer, nullable=True)
    condition = db.Column(db.String(100), nullable=False)  # e.g., injured, critical, dead
    admitted_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Victim {self.id} for Accident {self.accident_id}>'
