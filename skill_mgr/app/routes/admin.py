from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import User, Certificate, Skill
from app.extensions import db

from app.utils import roles_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
@roles_required('Admin')
def dashboard():
    # Filtering
    status_filter = request.args.get('status')
    dept_filter = request.args.get('department')
    
    faculty_query = User.query.filter_by(role='Faculty')
    if dept_filter:
        faculty_query = faculty_query.filter(User.department.ilike(f"%{dept_filter}%"))
    faculty_members = faculty_query.all()
    
    cert_query = Certificate.query
    if status_filter:
        cert_query = cert_query.filter_by(status=status_filter)
    
    all_certs = cert_query.order_by(Certificate.upload_date.desc(), Certificate.upload_time.desc()).all()
    
    # Stats for Charts
    stats = {
        'approved': Certificate.query.filter_by(status='Approved').count(),
        'pending': Certificate.query.filter_by(status='Pending').count(),
        'rejected': Certificate.query.filter_by(status='Rejected').count()
    }
    
    return render_template('admin/dashboard.html', 
                           faculty_members=faculty_members, 
                           all_certs=all_certs,
                           status_filter=status_filter,
                           dept_filter=dept_filter,
                           stats=stats)

@admin_bp.route('/certificate/review/<int:cert_id>', methods=['POST'])
@roles_required('Admin')
def review_certificate(cert_id):
    cert = Certificate.query.get_or_404(cert_id)
    action = request.form.get('action') # 'approve' or 'reject'
    remarks = request.form.get('remarks')
    
    if action == 'approve':
        cert.status = 'Approved'
    elif action == 'reject':
        cert.status = 'Rejected'
    
    cert.remarks = remarks
    db.session.commit()
    flash(f'Certificate {cert.status} successfully.', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/faculty/delete/<int:user_id>', methods=['POST'])
@roles_required('Admin')
def delete_faculty(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'Faculty':
        db.session.delete(user)
        db.session.commit()
        flash(f'Faculty member {user.name} and all their records deleted.', 'success')
    return redirect(url_for('admin.dashboard'))
