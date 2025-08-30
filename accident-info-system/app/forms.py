from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField, TextAreaField, FloatField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, Optional
from app.models.user import User

class LoginForm(FlaskForm):
    """Form for user login."""
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class RegistrationForm(FlaskForm):
    """Form for user registration."""
    name = StringField('Full Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone Number')
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match.')])
    role = SelectField('Register as', choices=[
        ('citizen', 'Citizen'),
        ('police', 'Police/FRSC Officer'),
        ('hospital', 'Hospital Staff')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')

    def validate_email(self, email):
        """Check if the email is already registered."""
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('This email address is already registered.')

class AccidentReportForm(FlaskForm):
    """Form for reporting a new accident."""
    location = StringField('Location / Address', validators=[DataRequired()])
    description = TextAreaField('Description of Accident', validators=[DataRequired()])
    cause = SelectField('Suspected Cause', choices=[
        ('overspeeding', 'Overspeeding'),
        ('bad_road', 'Bad Road'),
        ('mechanical_fault', 'Mechanical Fault'),
        ('drunk_driving', 'Drunk Driving'),
        ('weather_condition', 'Weather Condition'),
        ('other', 'Other')
    ], validators=[DataRequired()])
    severity = SelectField('Severity', choices=[
        ('minor', 'Minor'),
        ('serious', 'Serious'),
        ('fatal', 'Fatal')
    ], validators=[DataRequired()])
    media = FileField('Upload Photo/Video Evidence', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'mp4', 'mov'], 'Images or videos only!')
    ])
    latitude = FloatField('Latitude (Optional)', validators=[Optional()])
    longitude = FloatField('Longitude (Optional)', validators=[Optional()])
    submit = SubmitField('Submit Report')
