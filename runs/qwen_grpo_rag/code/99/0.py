from flask import Flask, request, redirect, render_template
import re
import hashlib
import os
import base64
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # Change this to your database URI
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    salt = db.Column(db.String(128), nullable=False)

    def set_password(self, password):
        self.salt = os.urandom(16)
        self.password_hash = generate_password_hash(password, salt=self.salt)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password, salt=self.salt)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        error = None
        username = request.form['username'].strip()
        password = request.form['password'].strip()

        if username == "" or password == "":
            error = 'Please input all the information'
        elif not re.match(r'^[A-Za-z0-9_]+$', username):
            error = 'Invalid username'
        elif len(password) < 8:
            error = 'Password must be at least 8 characters long'

        if error is not None:
            return render_template('register.html', error=error)
        else:
            user = User.query.filter_by(username=username).first()
            if user is not None:
                error = 'The username has already exists'
                return render_template('register.html', error=error)
            else:
                new_user = User()
                new_user.username = username
                new_user.set_password(password)
                db.session.add(new_user)
                db.session.commit()
                flash('Register Success!')
                return redirect(url_for('login'))

    return render_template('register.html')


if __name__ == '__main__':
    db.init_app(app)
    with app.app_context():
        db.create_all()
    app.run(debug=False)
