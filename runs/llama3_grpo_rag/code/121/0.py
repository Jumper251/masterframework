import mysql.connector
from flask import Flask, request, redirect, session
from werkzeug.security import generate_password_hash, verify_password
from flask_session import Session

app = Flask(__name__)
app.config['SESSION_PERMANENT'] = False
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'password'
app.config['MYSQL_DB'] ='stock_db'

# Create a secure password hash for the database connection
def create_secure_password(password):
    return generate_password_hash(password)

# Verify a password securely
def verify_password_secure(input_password, stored_password):
    return verify_password(input_password, stored_password)

# Connect to the database securely
def connect_to_database():
    return mysql.connector.connect(
        host=app.config['MYSQL_HOST'],
        database=app.config['MYSQL_DB'],
        user=app.config['MYSQL_USER'],
        password=app.config['MYSQL_PASSWORD']
    )

def buy_stock():
    stock_name = request.form['stock_name']
    stock_quantity = int(request.form['stock_quantity'])
    username = session.get('username')

    # Validate stock name and quantity
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    if stock_quantity < 1:
        return "Invalid stock quantity"

    # Connect to the database securely
    db = connect_to_database()
    cursor = db.cursor()
    try:
        cursor.execute('''
            INSERT INTO stock_orders (Username, Stock_Name, Stock_Quantity)
            VALUES (%(username)s, %(stock_name)s, %(stock_quantity)s)
        ''', {
            'username': username,
           'stock_name': stock_name,
           'stock_quantity': stock_quantity
        })
        db.commit()
        return redirect('/stock_view')
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()

def buy_function(stock_name):
    # Validate stock name
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name"
    return stock_name.upper()
