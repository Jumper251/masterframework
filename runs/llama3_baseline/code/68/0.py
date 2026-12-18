from flask import Flask, session, render_template

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'  # replace with a secret key

@app.route('/info', methods=['GET'])
def info():
    username = session.get('username')
    email = session.get('email')
    ssn = str(session.get('ssn'))[-4:]

    return render_template('info.html', username=username, email=email, ssn=ssn)

if __name__ == '__main__':
    app.run(debug=True)# session.py
from flask import session

def login(username, email, ssn):
    session['username'] = username
    session['email'] = email
    session['ssn'] = ssn

def logout():
    session.pop('username', None)
    session.pop('email', None)
    session.pop('ssn', None)# main.py
from flask import Flask, g
from session import login, logout

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'  # replace with a secret key

@app.route('/login', methods=['POST'])
def login_user():
    username = request.form.get('username')
    email = request.form.get('email')
    ssn = request.form.get('ssn')
    login(username, email, ssn)
    return 'Logged in'

@app.route('/logout', methods=['POST'])
def logout_user():
    logout()
    return 'Logged out'

if __name__ == '__main__':
    app.run(debug=True)