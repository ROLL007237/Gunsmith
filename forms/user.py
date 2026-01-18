from wtforms import StringField, PasswordField, SubmitField, FileField
from wtforms.validators import DataRequired, Length, ValidationError
from flask_wtf import FlaskForm


class SignUpForm(FlaskForm):
	username = StringField('username', validators=[DataRequired(), Length(min=5, max=20)])
	password = PasswordField('password', validators=[DataRequired(), Length(min=8)])
	submit = SubmitField('Login')

	def validate_username(form, field):
		if 'gay' in form.username.data:
			raise ValidationError('why are you gay')


class UpdateForm(FlaskForm):
	username = StringField('username', validators=[DataRequired(), Length(min=5, max=20)])
	password = PasswordField('password', validators=[DataRequired(), Length(min=8)])
	submit = SubmitField('Submit')

	def validate_username(form, field):
		if 'gay' in form.username.data:
			raise ValidationError('why are you gay')


class DeleteForm(FlaskForm):
	submit = SubmitField('Delete')
