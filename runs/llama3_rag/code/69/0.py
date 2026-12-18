from flask import Flask, request, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField
from wtforms.validators import InputRequired, Email, Length

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///example.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    ssn = db.Column(db.String(20), nullable=False)

class InfoForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired(), Length(min=4, max=80)])
    email = StringField('Email', validators=[InputRequired(), Email(), Length(min=6, max=120)])
    ssn = StringField('SSN', validators=[InputRequired(), Length(min=4, max=20)])

@app.route('/info', methods=['GET', 'POST'])
def info():
    form = InfoForm()
    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data
        ssn = form.ssn.data[-4:]  # Return last 4 digits of SSN
        user = User.query.filter_by(username=username, email=email, ssn=ssn).first()
        if user:
            return render_template('info.html', username=username, email=email, ssn=ssn)
        else:
            return 'User not found', 404
    return render_template('info.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)
