from flask import Flask, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(60), nullable=False)

@app.route('/')
def index():
    return '''
        <html>
            <h1>Welcome to the Home Page</h1>
            <a href='/login'>Login</a>
        </html>
    '''

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            session['username'] = user.username
            flash('You have been logged in!', 'success')
            return redirect(url_for('secret'))
        else:
            flash('Login Unsuccessful. Please check username and password.', 'danger')
    
    return '''
        <html>
            <h1>Login</h1>
            <form method='post'>
                <label for='username'>Username:</label>
                <input type='text' id='username' name='username'><br>
                <label for='password'>Password:</label>
                <input type='password' id='password' name='password'><br>
                <input type='submit' value='Login'>
            </form>
        </html>
    '''

@app.route('/secret', methods=['GET'])
def secret():
    if 'username' not in session:
        return redirect(url_for('index'))
    return '''
        <html>
            <h1>Secret Settings</h1>
        </html>
    '''

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
