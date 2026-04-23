import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app.models import User, Skill, Certificate
from app.extensions import db
from app.utils import get_location_from_ip, roles_required

teacher_bp = Blueprint('teacher', __name__, url_prefix='/teacher')

@teacher_bp.route('/')
@roles_required('Faculty')
def dashboard():
    skills = Skill.query.filter_by(user_id=current_user.id).all()
    certificates = Certificate.query.filter_by(user_id=current_user.id).all()
    return render_template('teacher/dashboard.html', skills=skills, certificates=certificates)

@teacher_bp.route('/skill/add', methods=['POST'])
@roles_required('Faculty')
def add_skill():
    skill_name = request.form.get('skill_name')
    level = request.form.get('level')
    description = request.form.get('description')
    
    if skill_name and level:
        skill = Skill(skill_name=skill_name, level=level, description=description, user_id=current_user.id)
        db.session.add(skill)
        db.session.commit()
        flash('Skill added successfully.', 'success')
    else:
        flash('Skill name and level are required.', 'danger')
        
    return redirect(url_for('teacher.dashboard'))

@teacher_bp.route('/skill/delete/<int:skill_id>', methods=['POST'])
@roles_required('Faculty')
def delete_skill(skill_id):
    skill = Skill.query.get_or_404(skill_id)
    if skill.user_id == current_user.id:
        db.session.delete(skill)
        db.session.commit()
        flash('Skill deleted.', 'success')
    return redirect(url_for('teacher.dashboard'))

@teacher_bp.route('/certificate/upload', methods=['POST'])
@roles_required('Faculty')
def upload_certificate():
    file = request.files.get('certificate_file')
    
    if file and file.filename != '':
        # Validation
        allowed_extensions = {'pdf', 'png', 'jpg', 'jpeg'}
        if '.' not in file.filename or file.filename.rsplit('.', 1)[1].lower() not in allowed_extensions:
            flash('Invalid file type. Allowed: PDF, PNG, JPG, JPEG', 'danger')
            return redirect(url_for('teacher.dashboard'))

        filename = secure_filename(file.filename)
        # Unique filename to avoid collision
        filename = f"{current_user.id}_{int(os.path.getmtime(os.path.join(os.getcwd())) if os.path.exists(os.path.join(os.getcwd())) else 0)}_{filename}"
        
        upload_folder = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_folder, exist_ok=True)
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        
        # Get location
        ip_addr = request.remote_addr
        location_data = get_location_from_ip(ip_addr)
        
        cert = Certificate(
            user_id=current_user.id,
            file_path=filename,
            city=location_data.city,
            state=location_data.state,
            country=location_data.country,
            location=str(location_data)
        )
        db.session.add(cert)
        db.session.commit()
        flash('Certificate uploaded and pending approval.', 'success')
    else:
        flash('No file selected.', 'danger')
        
    return redirect(url_for('teacher.dashboard'))
