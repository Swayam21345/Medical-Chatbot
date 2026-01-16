from .. import db
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True)

class SymptomLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    symptom = db.Column(db.String(128))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)