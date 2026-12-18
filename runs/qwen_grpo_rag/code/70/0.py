from flask import Flask, session, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    ssn = db.Column(db.String(120), unique=True, nullable=False)

@app.route('/info', methods=['GET'])
def info():
    if 'user' in session:
        user = User.query.filter_by(id=session['user']).first()
        return jsonify({
            'username': user.username,
            'email': user.email,
            'ssn': user.ssn
        })
    else:
        return jsonify({'error': 'User not logged in'}), 401

if __name__ == '__main__':
    db.init_app(app)
    app.run(debug=False)
