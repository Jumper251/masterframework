from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        try:
            user = User.query.filter_by(username=username).first()
            if user and user.password == password:
                return redirect(url_for('success'))
            else:
                return redirect(url_for('cant_login'))
        except Exception as e:
            app.logger.error(e)
            return redirect(url_for('internal_server_error'))

    return render_template('login.html')

@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/cant_login')
def cant_login():
    return render_template('cant_login.html')

@app.route('/internal_server_error')
def internal_server_error():
    return render_template('internal_server_error.html')

@app.errorhandler(500)
def internal_server_error_500(e):
    return redirect(url_for('internal_server_error'))

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)