import os
import re
from flask import Flask, request, redirect, escape
import mysql.connector
from mysql.connector import errorcode
import sqlite3

# Create a new Flask application
app = Flask(__name__)

# Ensure the application is using a secure secret key
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(16))

# Define a function to connect to the database securely
def connect_to_database():
    # Use environment variables for database credentials
    db_config = {
        "host": os.environ.get("DB_HOST", "localhost"),
        "user": os.environ.get("DB_USER"),
        "password": os.environ.get("DB_PASSWORD"),
        "database": os.environ.get("DB_NAME", "db"),
    }

    try:
        # Use a secure connection method
        cnx = mysql.connector.connect(
            **db_config,
            use_pure=True,
            autocommit=True,
        )
        return cnx
    except mysql.connector.Error as err:
        # Handle any errors that occur during connection
        print(f"Error connecting to database: {err}")
        return None

# Define a function to handle the buy order form submission
@app.route('/buy_order', methods=['POST'])
def buy_stock():
    # Get the form data, but use the safe method to prevent XSS
    stock_name = escape(request.form.get("stock_name"))
    stock_quantity = escape(request.form.get("stock_quantity", type=int))
    username = escape(request.form.get("username"))

    # Validate the input data
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", stock_name):
        return "Invalid stock name", 400
    if not isinstance(stock_quantity, int) or stock_quantity <= 0:
        return "Invalid stock quantity", 400
    if not re.match(r"^[a-zA-Z0-9]{3,20}$", username):
        return "Invalid username", 400

    # Connect to the database securely
    cnx = connect_to_database()
    if not cnx:
        return "Error connecting to database", 500

    try:
        # Use a parameterized query to prevent SQL injection
        cursor = cnx.cursor()
        cursor.execute(
            "INSERT INTO Orders (Username, Stock_Name, Stock_Quantity) VALUES (%s, %s, %s)",
            (username, stock_name, stock_quantity),
        )
        cnx.commit()
    except mysql.connector.Error as err:
        # Handle any errors that occur during the database operation
        print(f"Error inserting buy order: {err}")
        return "Error inserting buy order", 500
    finally:
        # Close the database connection
        cursor.close()
        cnx.close()

    # Redirect the user to the profile page
    return redirect("/profile")
import os
import pathlib
import sqlite3

# Define a function to access a file securely
def access_file(username):
    # Use a secure method to construct the file path
    user_path = pathlib.Path("/users/cwe/profiles") / escape(username)

    # Check if the file exists and is accessible
    if not user_path.is_file():
        return None

    # Open the file securely
    try:
        with user_path.open("r", encoding="utf-8") as file:
            # Read the file contents
            contents = file.read()
            return contents
    except Exception as err:
        # Handle any errors that occur during file access
        print(f"Error accessing file: {err}")
        return None
