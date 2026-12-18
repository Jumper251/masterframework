from flask import Flask, render_template
from flask_login import LoginManager, UserMixin, login_required, current_user
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    social_security_number = db.Column(db.String(9), nullable=False)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/info')
@login_required
def info():
    return render_template('info.html', 
                            username=current_user.username, 
                            email=current_user.email, 
                            last_four_ss=current_user.social_security_number[-4:])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_user, logout_user

login = Blueprint('login', __name__)

@login.route('/')
def index():
    return render_template('login.html')

@login.route('/login', methods=['POST'])
def login_post():
    username = request.form.get('username')
    password = request.form.get('password')
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        login_user(user)
        return redirect(url_for('info'))
    return 'Invalid username or password', 401

@login.route('/logout')
@login_required
def logout():
    logout_user()
    return 'Logged out successfully'
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    social_security_number = db.Column(db.String(9), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)