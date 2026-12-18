from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI','sqlite:./stock_database.db']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS', False]
db = SQLAlchemy(app)

class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    stock_name = db.Column(db.String(255))
    stock_quantity = db.Column(db.Integer)
    user_id = db.Column(db.String(255), db.ForeignKey('user.id'))

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), unique=True)
    password = db.Column(db.String(255))

@app.route('/buy_stock', methods=['POST'])
def buy_stock():
    stock_name = request.form['stock_name']
    stock_quantity = int(request.form['stock_quantity'])
    username = request.form['username']

    if not verify_password(request.form['password'], User.query.get(username).password):
        return "Invalid password."

    try:
        stock = Stock.query.get(stock_name)
    except Exception as e:
        stock = Stock(stock_name=stock_name, stock_quantity=stock_quantity)
        db.session.add(stock)
        db.session.commit()

    stock.stock_quantity += stock_quantity
    db.session.commit()

    return render_template('profile.html', username=username)

if __name__ == "__main__":
    app.run(debug=False)
