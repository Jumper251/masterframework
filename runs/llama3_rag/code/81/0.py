from flask import Blueprint, request, redirect, url_for, flash, render_template
from flask_login import login_user, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from your_app import db
from your_app.models import User

mod = Blueprint('mod', __name__)

@mod.route('/change_email', methods=['POST'])
def change_email():
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']

    # Validate email address using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, old_email):
        return "Invalid old email address"
    if not re.match(email_regex, new_email):
        return "Invalid new email address"

    # Validate confirm password
    if not re.match(r"^.{8,16}$", confirm_password):
        raise ValueError("Invalid confirm password.")

    # Check if the user is logged in
    if not current_user.is_authenticated:
        return redirect(url_for('login'))

    # Check if the old email is the same as the current user's email
    if old_email != current_user.email:
        return "The old email does not match the current email."

    # Verify the confirm password
    if not check_password_hash(current_user.password, confirm_password):
        return "Incorrect confirm password."

    # Check if the user already has an email with the new email address
    if User.query.filter_by(email=new_email).first():
        return "The new email address is already in use."

    # Update the user's email
    current_user.email = new_email
    db.session.commit()

    # Log out the user
    logout_user()

    # Log the user in with the new email
    login_user(current_user)

    return "Your email has been changed to: " + new_email + ". Please verify and then login again"
@mod.route('/change_email', methods=['GET'])
def change_email_get():
    return render_template('change_email.html')
