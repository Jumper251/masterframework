from flask import Flask, request, redirect, session
from flask_sqlalchemy import Session
from werkzeug.security import check_password_hash, generate_password
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_uri'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))
    salt = db.Column(db.String(255))

def check_credentials(username, password):
    user = User.query.get(username)
    if user and check_password_hash(password, user.password):
        return True
    return False

def login(username, password):
    if check_credentials(username, password):
        session['username'] = username
        return True
    return False

def logout():
    session.pop('username', None)

@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']
    if login(username, password):
        return redirect('/')
    return redirect('/login')

@app.route('/login')
def login_get():
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']
    if len(password) < 8 or len(password) > 16:
        return "Error: password must be of proper size"
    salt = os.urandom(16)
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password, salt) VALUES (%s, %s, %s)"
    try:
        c.execute(query, (username, encoded_hashed_password, encoded_salt))
        db.commit()
    except:
        db.rollback()
    db.close()
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=False)
