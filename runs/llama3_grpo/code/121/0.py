import sqlite3
from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'your_database_name.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), unique=True)
    quantity = db.Column(db.Integer)

    def __repr__(self):
        return f"Stock('{self.name}', '{self.quantity}')"

def buy_stock():
    stock_name = request.form.get('stock_name')
    stock_quantity = int(request.form.get('stock_quantity'))
    stock = Stock.query.get(stock_name)

    if stock:
        if stock.quantity >= stock_quantity:
            stock.quantity -= stock_quantity
            db.session.commit()
            db.session.close()
            return "Stock purchased successfully!"
        else:
            return "Not enough stock available."
    else:
        return "Stock does not exist."

def buy_function(stock_name):
    # Simulate stock API call to check if stock exists
    # In a real scenario, you would call a stock API to check if the stock exists
    # Here, I'm assuming that the stock exists
    stock = Stock.query.get(stock_name)

    if stock:
        stock.quantity += 1
        db.session.commit()
        db.session.close()
        return True
    else:
        return False

@app.route('/buy_stock', methods=['POST'])
def buy_stock_form():
    stock_name = request.form.get('stock_name')
    stock_quantity = int(request.form.get('stock_quantity'))
    if buy_stock():
        return "Stock purchased successfully!"
    else:
        return "Error purchasing stock."
