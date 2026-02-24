import os
from flask import render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required
from werkzeug.utils import secure_filename
from app import db
from app.students import bp
from app.students.forms import StudentForm
from app.models import Student

def save_picture(form_picture):
    filename = secure_filename(form_picture.filename)
    # Add unique identifier to avoid name collisions
    import uuid
    filename = str(uuid.uuid4())[:8] + "_" + filename
    picture_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    form_picture.save(picture_path)
    return filename

@bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('search', '')
    dept_filter = request.args.get('department', '')
    
    query = Student.query
    
    if search_query:
        query = query.filter(
            (Student.first_name.ilike(f'%{search_query}%')) |
            (Student.last_name.ilike(f'%{search_query}%')) |
            (Student.roll_number.ilike(f'%{search_query}%')) |
            (Student.email.ilike(f'%{search_query}%'))
        )
    
    if dept_filter:
        query = query.filter_by(department=dept_filter)
        
    pagination = query.order_by(Student.created_at.desc()).paginate(page=page, per_page=10, error_out=False)
    students = pagination.items
    
    departments = [d[0] for d in db.session.query(Student.department).distinct().all() if d[0]]
    
    return render_template('students/index.html', title='Student List', 
                           students=students, pagination=pagination,
                           search=search_query, department=dept_filter,
                           departments=departments)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    form = StudentForm()
    if form.validate_on_submit():
        image_file = 'default.jpg'
        if form.profile_image.data:
            image_file = save_picture(form.profile_image.data)
            
        student = Student(
            roll_number=form.roll_number.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            email=form.email.data,
            phone=form.phone.data,
            date_of_birth=form.date_of_birth.data,
            gender=form.gender.data,
            department=form.department.data,
            year=form.year.data,
            address=form.address.data,
            profile_image=image_file,
            status=form.status.data
        )
        db.session.add(student)
        db.session.commit()
        flash('Student added successfully!', 'success')
        return redirect(url_for('students.index'))
    return render_template('students/form.html', title='Add Student', form=form)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    student = Student.query.get_or_404(id)
    form = StudentForm(original_roll_number=student.roll_number, original_email=student.email)
    
    if form.validate_on_submit():
        if form.profile_image.data:
            student.profile_image = save_picture(form.profile_image.data)
            
        student.roll_number = form.roll_number.data
        student.first_name = form.first_name.data
        student.last_name = form.last_name.data
        student.email = form.email.data
        student.phone = form.phone.data
        student.date_of_birth = form.date_of_birth.data
        student.gender = form.gender.data
        student.department = form.department.data
        student.year = form.year.data
        student.address = form.address.data
        student.status = form.status.data
        
        db.session.commit()
        flash('Student updated successfully!', 'success')
        return redirect(url_for('students.index'))
    elif request.method == 'GET':
        form.roll_number.data = student.roll_number
        form.first_name.data = student.first_name
        form.last_name.data = student.last_name
        form.email.data = student.email
        form.phone.data = student.phone
        form.date_of_birth.data = student.date_of_birth
        form.gender.data = student.gender
        form.department.data = student.department
        form.year.data = student.year
        form.address.data = student.address
        form.status.data = student.status
        
    return render_template('students/form.html', title='Edit Student', form=form, student=student)

@bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully!', 'success')
    return redirect(url_for('students.index'))

@bp.route('/profile/<int:id>')
@login_required
def profile(id):
    student = Student.query.get_or_404(id)
    return render_template('students/profile.html', title='Student Profile', student=student)
