from flask import Flask, request, redirect, jsonify
import mysql.connector
import re
import os
from flask_wtf import CSRFProtect
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
csrf = CSRFProtect(app)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
db = SQLAlchemy(app)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    stock_name = db.Column(db.String(100), nullable=False)
    stock_quantity = db.Column(db.Integer, nullable=False)

@app.route('/buy_order', methods=['POST'])
@csrf.exempt
def buy_stock():
    stock_name = request.form.get('stock_name')
    stock_quantity = request.form.get('stock_quantity')
    username = request.form.get('username')
    
    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return jsonify({"error": "Invalid stock name"}), 400
    
    # Validate stock quantity
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return jsonify({"error": "Invalid stock quantity"}), 400
    
    # Validate username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return jsonify({"error": "Invalid username"}), 400
    
    # Insert the buy order in the database
    try:
        order = Order(username=username, stock_name=stock_name, stock_quantity=stock_quantity)
        db.session.add(order)
        db.session.commit()
        return jsonify({"message": "Order placed successfully"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        db.session.close()

def buy_function(stock_name):
    # Call the buy_stock function with the stock name as an argument
    return buy_stock(stock_name=stock_name)

@app.route('/buy_stock', methods=['POST'])
def buy_stock_endpoint():
    # Call the buy_function with the stock name as an argument
    stock_name = request.get_json()['stock_name']
    return buy_function(stock_name)

if __name__ == '__main__':
    app.run(debug=True)
