from datetime import datetime, timezone
from flask_login import UserMixin
from .extensions import db
from .extensions import login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='Faculty') # 'Admin' or 'Faculty'
    department = db.Column(db.String(100), nullable=True)
    
    skills = db.relationship('Skill', backref='user', lazy=True, cascade="all, delete-orphan")
    certificates = db.relationship('Certificate', backref='user', lazy=True, cascade="all, delete-orphan")

class Skill(db.Model):
    __tablename__ = 'skills'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    skill_name = db.Column(db.String(150), nullable=False)
    level = db.Column(db.String(50), nullable=False) # Beginner, Intermediate, Expert
    description = db.Column(db.Text, nullable=True)

class Certificate(db.Model):
    __tablename__ = 'certificates'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    file_path = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Pending') # Pending, Approved, Rejected
    remarks = db.Column(db.Text, nullable=True)
    upload_date = db.Column(db.Date, nullable=False, default=lambda: datetime.now(timezone.utc).date())
    upload_time = db.Column(db.Time, nullable=False, default=lambda: datetime.now(timezone.utc).time())
    
    # Location tracking (Requirement 5/6)
    city = db.Column(db.String(100), nullable=True)
    state = db.Column(db.String(100), nullable=True)
    country = db.Column(db.String(100), nullable=True)
    location = db.Column(db.String(255), nullable=True) # Combined location string if needed

