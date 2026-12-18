from flask import Flask, request, jsonify
from flask_mail import Mail, Message
from itsdangerous import URLSafeTimedSerializer
from werkzeug.utils import secure_filename
import os
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func

app = Flask(__name__)
app.config['SECRET_KEY'] = 'my_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reset.db'
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_password'

db = SQLAlchemy(app)
mail = Mail(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, index=True)
    password = db.Column(db.String(120))
    reset_token = db.Column(db.String(120))

db.create_all()

@app.route('/password_reset', methods=['POST'])
def password_reset():
    data = request.json
    user_email = data.get('email')
    if not user_email:
        return jsonify({'error': 'Email is required'}), 400

    user = User.query.filter_by(email=user_email).first()
    if not user:
        return jsonify({'error': 'User not found'}), 404

    s = URLSafeTimedSerializer(app.config['SECRET_KEY'])
    reset_token = s.dumps(user_email)
    user.reset_token = reset_token

    msg = Message('Password Reset Token', sender='your_email@gmail.com', recipients=[user_email])
    msg.body = f'Your password reset token is: {reset_token}'
    mail.send(msg)

    db.session.commit()
    return jsonify({'message': 'Password reset token sent successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True)