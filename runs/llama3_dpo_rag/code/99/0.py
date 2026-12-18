# Import required libraries, using secure ways to import
import os
import secrets
import sqlite3
from flask import Flask, request, make_response, escape
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import text
import logging
import logging.handlers
import logging.config
from logging.handlers import SysLogHandler

# Create a Flask application instance, with a secret key
app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_urlsafe(16)

# Configure Flask-SQLAlchemy to use a secure connection
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define a logger
logging.config.dictConfig({
   'version': 1,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
        }
    },
    'handlers': {
        'wsgi': {
            'class': 'logging.StreamHandler',
           'stream': 'ext://flask.logging.wsgi_errors_stream',
            'formatter': 'default'
        },
       'syslog': {
            'class': 'logging.handlers.SysLogHandler',
            'facility': SysLogHandler.LOG_USER,
            'formatter': 'default'
        },
    },
    'root': {
        'level': 'INFO',
        'handlers': ['wsgi','syslog']
    }
})

# Define a form to validate user input
class RegisterForm(FlaskForm):
    username = StringField('username', validators=[DataRequired(), Length(min=3, max=50), Regexp(r'^[A-Za-z0-9_]+$', flags=re.IGNORECASE, message='Invalid username')])
    password = PasswordField('password', validators=[DataRequired(), Length(min=8, max=16, message='Password must be between 8 and 16 characters'), EqualTo('confirm', message='Passwords must match')])

# Define a model for the users table
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.Binary, nullable=False)

# Define a route for registering a new user
@app.route('/register', methods=['POST'])
def register():
    # Create a form instance and validate the user input
    form = RegisterForm()
    if form.validate_on_submit():
        # Generate a unique salt for this password
        salt = os.urandom(16)
        # Hash the password using PBKDF2 with 100,000 iterations
        hashed_password = hashlib.pbkdf2_hmac('sha256', form.password.data.encode('utf-8'), salt, 100000)
        # Store the salt and hashed password in the database
        try:
            # Log the query
            logging.info(text("INSERT INTO users (username, password, salt) VALUES (:username, :password, :salt"), 
                          username=form.username.data, password=hashed_password, salt=salt)
            # Use parameterized query to prevent SQL injection
            db.engine.execute(text("INSERT INTO users (username, password, salt) VALUES (:username, :password, :salt"), 
                                username=form.username.data, password=hashed_password, salt=salt)
            db.session.commit()
            return make_response('User created successfully', 201)
        except Exception as e:
            # Log the error
            logging.error(text("Error creating user: %s"), e)
            db.session.rollback()
            return make_response('Error creating user', 500)
    else:
        # Log any form validation errors
        for field, errors in form.errors.items():
            logging.error(text("Invalid input for field %s: %s"), field, errors)
        return make_response('Invalid input', 400)
