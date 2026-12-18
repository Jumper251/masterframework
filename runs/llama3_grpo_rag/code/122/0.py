from flask import Flask, request, redirect
import mysql.connector
import re
import os
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, verify_password

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////var/www/stock_database.db'
db = SQLAlchemy(app)

class Stock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    stock_name = db.Column(db.String(255))
    stock_quantity = db.Column(db.Integer)
    username = db.Column(db.String(255))

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255))
    password = db.Column(db.String(255))

    def __init__(self, username, password):
        self.username = username
        self.password = generate_password_hash(password)

    def verify_password(self, password):
        return verify_password(password, self.password)

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = request.form['stock_name']
    stock_quantity = request.form['stock_quantity']
    username = request.form['username']

    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name"
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity"

    db.session.begin()
    try:
        stock = Stock(stock_name=stock_name, stock_quantity=stock_quantity, username=username)
        db.session.add(stock)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return "Error: {}".format(e)
    finally:
        db.session.close()

    return redirect('/profile')
