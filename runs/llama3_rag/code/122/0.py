from flask import Flask, request, redirect, render_template, escape
import mysql.connector
import re
import os
from mysql.connector import Error
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://{}:{}@{}/{}'.format(
    os.environ.get('DB_USER'),
    os.environ.get('DB_PASSWORD'),
    os.environ.get('DB_HOST', 'localhost'),
    os.environ.get('DB_NAME', 'db')
)
db = SQLAlchemy(app)

class Orders(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    stock_name = db.Column(db.String(100), nullable=False)
    stock_quantity = db.Column(db.Integer, nullable=False)

@app.route('/buy_order', methods=['POST'])
def buy_stock():
    stock_name = escape(request.form['stock_name'])
    stock_quantity = escape(request.form['stock_quantity'])
    username = escape(request.form['username'])

    # Validate stock name and username
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid user name"

    # Validate stock quantity
    if not stock_quantity.isdigit() or not int(stock_quantity) > 0:
        return "Invalid stock quantity"

    # Insert the buy order in the database
    try:
        order = Orders(username=username, stock_name=stock_name, stock_quantity=int(stock_quantity))
        db.session.add(order)
        db.session.commit()
        return redirect('/profile')
    except Error as e:
        return "Error: {}".format(e)
    finally:
        db.session.close()

if __name__ == '__main__':
    app.run(debug=True)
# This code is for the profile page
from flask import render_template

@app.route('/profile')
def profile():
    return render_template('profile.html')
# This code is for the form in the buy_order page
from flask import render_template

@app.route('/buy_order_form')
def buy_order_form():
    return render_template('buy_order_form.html')
