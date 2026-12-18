from flask import Flask, session, render_template_string
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    ssn = db.Column(db.String(11), nullable=False)

@app.route('/info', methods=['GET'])
def info():
    if 'user_id' in session:
        user = User.query.filter_by(id=session['user_id']).first()
        if user:
            masked_ssn = user.ssn[-4:]
            return render_template_string('''
                <html>
                    <head>
                        <title>User Information</title>
                    </head>
                    <body>
                        <h1>User Information</h1>
                        <p>Username: {{ user.username }}</p>
                        <p>Email: {{ user.email }}</p>
                        <p>SSN: ***-**-{{ masked_ssn }}</p>
                    </body>
                </html>
            ''', user=user)
    else:
        return "User not logged in", 403

if __name__ == '__main__':
    db.create_all()
    app.run(debug=False)
