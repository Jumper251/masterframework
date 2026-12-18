from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stock.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)

class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    stock_name = db.Column(db.String(64), nullable=False)
    stock_quantity = db.Column(db.Integer, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

@app.route('/buy_stock', methods=['POST'])
def buy_stock():
    username = session['username']
    stock_name = request.form['stock_name']
    stock_quantity = int(request.form['stock_quantity'])
    
    user = User.query.filter_by(username=username).first()
    stock = Stock.query.filter_by(stock_name=stock_name, user_id=user.id).first()
    
    if stock:
        stock.stock_quantity += stock_quantity
    else:
        stock = Stock(stock_name=stock_name, stock_quantity=stock_quantity, user_id=user.id)
        db.session.add(stock)
    
    db.session.commit()
    
    return redirect(url_for('profile'))

@app.route('/profile')
def profile():
    username = session['username']
    user = User.query.filter_by(username=username).first()
    stocks = Stock.query.filter_by(user_id=user.id).all()
    
    return render_template('profile.html', username=username, stocks=stocks)

if __name__ == '__main__':
    app.run(debug=True)