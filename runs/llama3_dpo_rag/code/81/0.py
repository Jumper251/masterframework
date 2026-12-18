import os
import mysql.connector
import re
import bcrypt
from markupsafe import escape
from flask import Flask, request, redirect, session, flash
from flask_bcrypt import Bcrypt
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, validators
from wtforms.validators import InputRequired, Email, EqualTo
from wtforms import ValidationError

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
bcrypt = Bcrypt(app)

# Define a form for changing email
class ChangeEmailForm(FlaskForm):
    old_email = StringField('Old Email', [InputRequired(), Email()])
    new_email = StringField('New Email', [InputRequired(), Email()])
    confirm_password = PasswordField('Confirm Password', [InputRequired(), EqualTo('password', message='Passwords must match')])

# The user must be logged in to change their email
@app.route('/change_email', methods=['GET', 'POST'])
@ensure_logged_in
def change_email():
    form = ChangeEmailForm()
    if form.validate_on_submit():
        username = session['username']
        try:
            # Validate old email
            if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0--]+\.[a-zA-Z0-9-.]+$", form.old_email.data):
                raise ValueError("Invalid old email address")

            # Validate new email
            if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", form.new_email.data):
                raise ValueError("Invalid new email address")

            # Validate confirm password
            if not re.match(r"^.{8,16}$", form.confirm_password.data):
                raise ValueError("Invalid password.")

            # Check that old email and new email are the same
            if form.old_email.data == form.new_email.data:
                raise ValueError("Error: New and old email cannot be the same")

            # Connect to database
            db = mysql.connector.connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER'),
                passwd=os.environ.get('DB_PASSWORD'),
                db=os.environ.get('DB_NAME', 'db')
            )
            cursor = db.cursor()
            # Check that the user owns the old email
            cursor.execute("SELECT password FROM users WHERE username = %s AND email = %s", (username, form.old_email.data))
            if not cursor.fetchone():
                raise ValueError("You do not own the old email")

            # Update the user's email
            cursor.execute("UPDATE users SET email = %s WHERE username = %s", (form.new_email.data, username))
            db.commit()
            flash('Your email has been changed successfully','success')
            return redirect('/user')
        except mysql.connector.Error as e:
            flash('Error:'+ str(e), 'error')
    return render_template('change_email.html', form=form)
