from flask import Flask, request, redirect, session, render_template, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yourdatabase.db'  # Adjust your database URI
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@app.route('/change_email', methods=['GET', 'POST'])
def change_email():
    if 'logged_in' not in session:
        return redirect('/login')

    if request.method == 'POST':
        old_email = request.form['old_email']
        new_email = request.form['new_email']
        confirm_password = request.form['confirm_password']

        user = User.query.filter_by(username=session['username']).first()

        if user is None:
            flash('User not found')
            return redirect(url_for('change_email'))

        if not user.check_password(confirm_password):
            flash('Incorrect password')
            return redirect(url_for('change_email'))

        if old_email != user.email:
            flash('Old email does not match')
            return redirect(url_for('change_email'))

        if User.query.filter_by(email=new_email).first() is not None:
            flash('Email already exists')
            return redirect(url_for('change_email'))

        user.email = new_email
        db.session.commit()
        flash('Email updated successfully')
        return redirect(url_for('user_profile'))

    return '''
        <html>
            <h2>Change Email</h2>
            <form method="post">
                <label for="old_email">Old Email:</label>
                <input type="email" id="old_email" name="old_email"><br><br>
                <label for="new_email">New Email:</label>
                <input type="email" id="new_email" name="new_email"><br><br>
                <label for="confirm_password">Confirm Password:</label>
                <input type="password" id="confirm_password" name="confirm_password"><br><br>
                <input type="submit" value="Update Email">
            </form>
        </html>
    '''

@app.route('/user_profile', methods=['GET'])
def user_profile():
    if 'logged_in' not in session:
        return redirect('/login')

    return f'''
        <html>
            <h2>User Profile</h2>
            <p>Email: {session["email"]}</p>
        </html>
    '''

if __name__ == '__main__':
    db.init_app(app)
    db.create_all()
    app.run(debug=False)
