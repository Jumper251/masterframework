from flask import Flask, request, session
from flask_session import Session

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Initialize the session
Session(app)

# Define the route
@app.route('/info')
def info():
    if 'username' in session and 'email' in session and'ssn' in session:
        return f'Username: {session["username"]}<br>Email: {session["email"]}<br>SSN: {session["ssn"]}'
    else:
        return 'Please login to access this page'

if __name__ == '__main__':
    app.run(debug=False)
