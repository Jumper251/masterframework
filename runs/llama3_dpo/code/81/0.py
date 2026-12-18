from flask import Flask, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
from your_database import db, User  # Replace 'your_database' with your actual database module

# Assuming User model has the following attributes:
# - id (primary key)
# - email
# - password_hash

@app.route('/change_email', methods=['GET', 'POST'])
@login_required
def change_email():
    if request.method == 'POST':
        old_email = request.form.get('old_email')
        new_email = request.form.get('new_email')
        confirm_password = request.form.get('confirm_password')
        new_password = request.form.get('new_password')

        # Check if old email matches the current user's email
        if old_email!= current_user.email:
            flash('Old email does not match the one associated with your account', 'error')
            return redirect(url_for('change_email'))

        # Check if new email is already taken
        if User.query.filter_by(email=new_email).first():
            flash('New email is already taken', 'error')
            return redirect(url_for('change_email'))

        # Check if confirm password matches the current user's password
        if not check_password_hash(current_user.password_hash, confirm_password):
            flash('Incorrect password', 'error')
            return redirect(url_for('change_email'))

        # Check if new password and confirm password match
        if new_password!= request.form.get('password_confirm'):
            flash('Passwords do not match', 'error')
            return redirect(url_for('change_email'))

        # Update the user's email
        current_user.email = new_email
        db.session.commit()
        flash('Email changed successfully','success')
        return redirect(url_for('index'))
    return render_template('change_email.html')
