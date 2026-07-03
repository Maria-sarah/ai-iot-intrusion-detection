from extensions import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150))
    email = db.Column(db.String(150), unique=True)
    password_hash = db.Column(db.String(255))
    role = db.Column(db.String(50))
    status = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class IntrusionCategory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category_name = db.Column(db.String(150))
    severity = db.Column(db.String(50))
    description = db.Column(db.Text)
    color_code = db.Column(db.String(20))

class IntrusionLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    source_ip = db.Column(db.String(50))
    destination_ip = db.Column(db.String(50))
    port = db.Column(db.Integer)
    protocol = db.Column(db.String(50))
    threat_score = db.Column(db.Float)
    category_id = db.Column(db.Integer, db.ForeignKey('intrusion_category.id'))
    detected_at = db.Column(db.DateTime, default=datetime.utcnow)

    category_id = db.Column(db.Integer, db.ForeignKey('intrusion_category.id'))
    
    # Add this line to link to the Category object
    category = db.relationship('IntrusionCategory', backref='logs')