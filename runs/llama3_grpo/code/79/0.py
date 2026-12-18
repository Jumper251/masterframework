from flask import Flask, request, redirect_url, render_template, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:////mydatabase.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

app.secret_key = b'\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a\x1a'

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True, index=True)
    password = db.Column(db.String(255))
    admin = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<User {self.username}>"

    def check_password(self, password):
        return password == self.password

class LoginForm:
    def __init__(self):
        self.username = ''
        self.password = ''

    def validate(self):
        if not self.username or not self.password:
            return False
        return True

    def get(self):
        return render_template('login.html')

    def post(self):
        if not self.validate():
            return "Invalid form", 400
        user = User.query.filter_by(username=self.username).first()
        if user and user.check_password(self.password):
            session['username'] = user.username
            session.modified = True
            if user.admin:
                return redirect('/admin_page')
            return redirect('/')
        return "Invalid username or password", 400

class AdminPage:
    def __init__(self):
        pass

    def get(self):
        return render_template('admin_page.html')

    def post(self):
        return "Admin page"

# Routes
app.add_url_rule('/login', 'login', LoginForm().get)
app.add_url_rule('/login', 'login_post', LoginForm().post, methods=['POST'])
app.add_url_rule('/admin_page', 'admin_page', AdminPage().get)
app.add_url_rule('/admin_page', 'admin_page_post', AdminPage().post, methods=['POST'])
