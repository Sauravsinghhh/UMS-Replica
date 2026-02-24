from flask import render_template
from flask_login import login_required
from app.main import bp
from app.models import Student

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    total_students = Student.query.count()
    active_students = Student.query.filter_by(status='Active').count()
    inactive_students = Student.query.filter_by(status='Inactive').count()
    recent_students = Student.query.order_by(Student.created_at.desc()).limit(5).all()
    
    return render_template('index.html', title='Dashboard', 
                           total_students=total_students,
                           active_students=active_students,
                           inactive_students=inactive_students,
                           recent_students=recent_students)
