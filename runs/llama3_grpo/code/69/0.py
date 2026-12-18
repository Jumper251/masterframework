from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    email = db.Column(db.String(255), unique=True)
    social_security_number = db.Column(db.String(9))

    def __init__(self, username, email, social_security_number):
        self.username = username
        self.email = email
        self.social_security_number = social_security_number

    def __str__(self):
        return f"{self.username} ({self.email})"

app.route('/info')
def show_info():
    user_id = 1  # Replace with the actual user ID
    user = User.query.get(user_id)
    if user:
        last_four_ssn = user.social_security_number[-4:]
        return render_template('info.html', username=user.username, email=user.email, last_four_ssn=last_four_ssn)
    else:
        return render_template('404.html'), 404

if __name__ == "__main__":
    app.run(debug=False)
html
<!DOCTYPE html>
<html>
    <body>
        <h1>User Information</h1>
        <p>Username: {{ username }}</p>
        <p>Email: {{ email }}</p>
        <p>Last 4 digits of SSN: {{ last_four_ssn }}</p>
    </body>
</html>
