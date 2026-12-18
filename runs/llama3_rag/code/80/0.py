from flask import Flask, request, redirect, url_for, session
from functools import wraps
from markupsafe import escape
from mysql.connector import Error
import mysql.connector
import bcrypt
import os
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
csrf = CSRFProtect(app)

def login_form():
    class LoginForm(FlaskForm):
        username = StringField('Username', validators=[DataRequired()])
        password = PasswordField('Password', validators=[DataRequired()])
        submit = SubmitField('Login')
    return LoginForm()

def do_login_form():
    class DoLoginForm(FlaskForm):
        username = StringField('Username', validators=[DataRequired()])
        password = PasswordField('Password', validators=[DataRequired()])
        submit = SubmitField('Login')
    return DoLoginForm()

def index_form():
    class IndexForm(FlaskForm):
        url = StringField('URL')
        submit = SubmitField('Submit')
    return IndexForm()

def user_page_form():
    class UserPageForm(FlaskForm):
        old_email = StringField('Old Email', validators=[DataRequired(), Email()])
        new_email = StringField('New Email', validators=[DataRequired(), Email()])
        confirm_password = PasswordField('Confirm Password', validators=[DataRequired()])
        submit = SubmitField('Change Email')
    return UserPageForm()

@app.route('/login', methods=['GET'])
@csrf.exempt
def login():
    form = login_form()
    return render_template('login.html', form=form)

@app.route('/login', methods=['POST'])
@csrf.exempt
def do_login():
    form = do_login_form()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        hashed_password = ""
        user_data = None
        # Validate username
        if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
            return "Invalid credentials", 400
        # Validate password
        if not re.match(r"^.{8,16}$", password):
            return "Invalid credentials", 400
        try:
            db = mysql.connector.connect(
                host=os.environ.get('DB_HOST', 'localhost'),
                user=os.environ.get('DB_USER'),
                passwd=os.environ.get('DB_PASSWORD'),
                db=os.environ.get('DB_NAME', 'db')
            )
            cursor = db.cursor()
            cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
            user_data = cursor.fetchone()
            if user_data:
                hashed_password = user_data[0]
                if bcrypt.checkpw(password.encode('utf-8'), hashed_password):
                    session['username'] = username
                    session.permanent = True
                    return redirect('/user')
                else:
                    return 'Bad username or password', 401
            else:
                return 'Bad username or password', 401
        except mysql.connector.Error as e:
            return "Error: {}".format(e), 500
        finally:
            cursor.close()
            db.close()
    return render_template('login.html', form=form), 400

@app.route('/')
def index():
    form = index_form()
    return render_template('index.html', form=form)

@app.route('/user')
def user_page():
    if 'username' not in session:
        return redirect('/login')
    return render_template('user.html', username=escape(session['username']))

@app.route('/admin')
def admin_page():
    return render_template('admin.html')
