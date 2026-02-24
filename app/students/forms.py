from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, DateField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, ValidationError, Optional
from app.models import Student

class StudentForm(FlaskForm):
    roll_number = StringField('Roll Number', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[Optional()])
    date_of_birth = DateField('Date of Birth', validators=[Optional()])
    gender = SelectField('Gender', choices=[('', 'Select Gender'), ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')], validators=[Optional()])
    department = SelectField('Department', choices=[('', 'Select Department'), ('Computer Science', 'Computer Science'), ('Electrical', 'Electrical'), ('Mechanical', 'Mechanical'), ('Business', 'Business'), ('Arts', 'Arts')], validators=[Optional()])
    year = SelectField('Year', choices=[('', 'Select Year'), ('1st Year', '1st Year'), ('2nd Year', '2nd Year'), ('3rd Year', '3rd Year'), ('4th Year', '4th Year')], validators=[Optional()])
    address = TextAreaField('Address', validators=[Optional()])
    profile_image = FileField('Profile Image', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
    status = SelectField('Status', choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active')
    submit = SubmitField('Save Student')

    def __init__(self, original_roll_number=None, original_email=None, *args, **kwargs):
        super(StudentForm, self).__init__(*args, **kwargs)
        self.original_roll_number = original_roll_number
        self.original_email = original_email

    def validate_roll_number(self, roll_number):
        if roll_number.data != self.original_roll_number:
            student = Student.query.filter_by(roll_number=roll_number.data).first()
            if student:
                raise ValidationError('Roll number already exists.')

    def validate_email(self, email):
        if email.data != self.original_email:
            student = Student.query.filter_by(email=email.data).first()
            if student:
                raise ValidationError('Email already registered.')
