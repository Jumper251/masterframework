# Import required libraries
from flask import Flask, request, redirect, url_for, session
from your_database import db  # Replace 'your_database' with your actual database module

# Assuming a form with'stock_name','stock_quantity', and 'username' fields
@app.route('/buy', methods=['POST'])
def create_buy_order():
    # Get form data from the request
    stock_name = request.form.get('stock_name')
    stock_quantity = int(request.form.get('stock_quantity'))
    username = session['username']

    # Validate input data
    if not stock_name or not stock_quantity or stock_quantity <= 0:
        # Handle invalid input
        return 'Invalid input', 400

    # Create a new buy order
    buy_order = {
        'username': username,
       'stock_name': stock_name,
        'quantity': stock_quantity,
        'timestamp': datetime.now()  # Assuming datetime is imported
    }

    # Insert the buy order into the database
    db.insert_buy_order(buy_order)

    # Redirect the user to the profile page
    return redirect(url_for('profile'))
